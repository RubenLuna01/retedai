"use client";

import { authenticatedFetch } from "@/lib/authenticated-fetch";

import { useState, useEffect, useRef } from "react";
import { AnalysisError } from "./AnalysisError";

type AnalysisResponse = {
  causes: string[];
  recommendations: { step: number; text: string }[];
  source_model: string;
  generated_at: string;
};

function isAnalysisResponse(value: unknown): value is AnalysisResponse {
  if (typeof value !== "object" || value === null || !("causes" in value) || !("recommendations" in value) || !("source_model" in value) || !("generated_at" in value)) {
    return false;
  }

  return Array.isArray(value.causes)
    && value.causes.every((cause: unknown) => typeof cause === "string")
    && Array.isArray(value.recommendations)
    && value.recommendations.every((recommendation: unknown) =>
      typeof recommendation === "object"
      && recommendation !== null
      && "step" in recommendation
      && typeof recommendation.step === "number"
      && "text" in recommendation
      && typeof recommendation.text === "string",
    )
    && typeof value.source_model === "string"
    && typeof value.generated_at === "string"
    && !Number.isNaN(Date.parse(value.generated_at));
}

async function readErrorMessage(response: Response): Promise<string> {
  let body: unknown;
  try {
    body = await response.json();
  } catch {
    return `Analysis failed (HTTP ${response.status}). Please try again.`;
  }

  if (typeof body === "object" && body !== null && "detail" in body && typeof body.detail === "string") {
    return body.detail;
  }

  return `Analysis failed (HTTP ${response.status}). Please try again.`;
}

export function AIAnalysisPanel({ caseId }: { caseId: string }) {
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [isLoadingSaved, setIsLoadingSaved] = useState(true);
  const [isGenerating, setIsGenerating] = useState(false);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [generationError, setGenerationError] = useState<string | null>(null);
  const [savedAnalysisRetry, setSavedAnalysisRetry] = useState(0);
  const activeCaseId = useRef(caseId);

  useEffect(() => {
    let ignore = false;

    async function displayMostRecentAnalysis() {
      if (activeCaseId.current !== caseId) {
        activeCaseId.current = caseId;
        setAnalysis(null);
        setGenerationError(null);
      }
      setIsLoadingSaved(true);
      setLoadError(null);

      try {
        const response = await authenticatedFetch(`/api/ai/cases/${encodeURIComponent(caseId)}/analysis`, {
          cache: "no-store",
        });
        let result: unknown;
        try {
          result = await response.json();
        } catch {
          throw new Error("Could not load saved analysis.");
        }
        if (ignore) return;

        if (!response.ok) {
          if (response.status === 404 && typeof result === "object" && result !== null
            && "detail" in result && result.detail === "No analysis yet") {
            setAnalysis(null);
            return;
          }
          throw new Error("Could not load saved analysis.");
        }

        if (!isAnalysisResponse(result)) {
          throw new Error("The analysis service returned an invalid response.");
        }

        setAnalysis(result);
      } catch {
        if (!ignore) {
          setLoadError("Could not load saved analysis. Please try again.");
        }
      } finally {
        if (!ignore) {
          setIsLoadingSaved(false);
        }
      }
    }

    void displayMostRecentAnalysis();
    return () => {
      ignore = true;
    };
  }, [caseId, savedAnalysisRetry]);

  async function analyzeCase() {
    setIsGenerating(true);
    setGenerationError(null);

    try {
      const response = await authenticatedFetch(`/api/ai/cases/${encodeURIComponent(caseId)}/analyze`, {
        method: "POST",
      });

      if (!response.ok) {
        setGenerationError(await readErrorMessage(response));
        return;
      }

      let result: unknown;
      try {
        result = await response.json();
      } catch {
        setGenerationError("The analysis service returned an invalid response. Please try again.");
        return;
      }

      if (!isAnalysisResponse(result)) {
        setGenerationError("The analysis service returned an invalid response. Please try again.");
        return;
      }

      setAnalysis(result);
      setLoadError(null);
    } catch {
      setGenerationError("Could not generate a new analysis. Please try again.");
    } finally {
      setIsGenerating(false);
    }
  }

  const isBusy = isLoadingSaved || isGenerating;

  return (
    <section className="panel aiAnalysisPanel" aria-labelledby="ai-analysis-heading" aria-busy={isBusy}>
      <div className="cardHeader">
        <div>
          <p className="eyebrow">Recommendations for review</p>
          <h2 id="ai-analysis-heading">AI analysis</h2>
        </div>
      </div>
      <p className="muted">
        Suggestions for engineer review only; they are not confirmed solutions. Viewing them does not approve the case diagnosis or execute troubleshooting steps.
      </p>
      <div className="analysisActions">
        <button type="button" onClick={analyzeCase} disabled={isBusy}>
          {isGenerating ? "Generating analysis…" : analysis ? "Re-analyze" : "Analyze with AI"}
        </button>
        {isLoadingSaved && (
          <span className="analysisLoading" role="status">
            <span className="analysisSpinner" aria-hidden="true" />
            Loading saved analysis…
          </span>
        )}
        {isGenerating && (
          <span className="analysisLoading" role="status">
            <span className="analysisSpinner" aria-hidden="true" />
            Generating analysis…
          </span>
        )}
        {loadError && !isLoadingSaved && (
          <button type="button" onClick={() => setSavedAnalysisRetry((retry) => retry + 1)}>
            Retry loading saved analysis
          </button>
        )}
      </div>

      <AnalysisError message={loadError} />
      <AnalysisError message={generationError} />

      {!isLoadingSaved && !analysis && !loadError && (
        <p className="muted">No analysis yet. Select Analyze with AI to create one.</p>
      )}

      {analysis && (
        <div className="analysisResults" aria-live="polite">
          <p className="muted">
            {analysis.source_model === "local"
              ? "Generic local guidance — not AI generated"
              : "AI-generated recommendations — unverified"}
          </p>
          <p className="muted">
            Last analyzed:{" "}
            <time dateTime={analysis.generated_at}>
              {new Date(analysis.generated_at).toLocaleString()}
            </time>
          </p>
          <div>
            <h3>Possible causes</h3>
            <ul>
              {analysis.causes.map((cause, index) => <li key={`${index}-${cause}`}>{cause}</li>)}
            </ul>
          </div>
          <div>
            <h3>Recommended troubleshooting steps</h3>
            <ol>
              {analysis.recommendations.map((recommendation) => (
                <li key={recommendation.step} value={recommendation.step}>{recommendation.text}</li>
              ))}
            </ol>
          </div>
        </div>
      )}
    </section>
  );
}
