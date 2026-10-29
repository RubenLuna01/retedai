"use client";

import { useState, useEffect } from "react";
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
  const [isLoading, setIsLoading] = useState(true);
  const [message, setMessage] = useState<string | null>(null);

  useEffect(() => {
    let ignore = false;

    async function displayMostRecentAnalysis() {
      setIsLoading(true);
      setAnalysis(null);
      setMessage(null);

      try {
        // TODO (frontend auth task): use the shared authenticated request helper here.
        // The AI service requires a valid bearer token; do not bypass authentication.
        const response = await fetch(`/api/ai/cases/${encodeURIComponent(caseId)}/analysis`, {
          cache: "no-store",
        });
        const result: unknown = await response.json();
        if (ignore) return;

        if (!response.ok) {
          if (response.status === 404 && typeof result === "object" && result !== null
            && "detail" in result && result.detail === "No analysis yet") {
            return;
          }
          throw new Error("Could not load saved analysis.");
        }

        if (!isAnalysisResponse(result)) {
          setMessage("The analysis service returned an invalid response. Please try again.");
          return;
        }

        setAnalysis(result);
      } catch {
        if (!ignore) {
          setMessage("Could not load saved analysis. Please try again.");
        }
      } finally {
        if (!ignore) {
          setIsLoading(false);
        }
      }
    }

    void displayMostRecentAnalysis();
    return () => {
      ignore = true;
    };
  }, [caseId]);

  async function analyzeCase() {
    setIsLoading(true);
    setMessage(null);

    try {
      const response = await fetch(`/api/ai/cases/${encodeURIComponent(caseId)}/analyze`, {
        method: "POST",
      });

      if (!response.ok) {
        setMessage(await readErrorMessage(response));
        return;
      }

      let result: unknown;
      try {
        result = await response.json();
      } catch {
        setMessage("The analysis service returned an invalid response. Please try again.");
        return;
      }

      if (!isAnalysisResponse(result)) {
        setMessage("The analysis service returned an invalid response. Please try again.");
        return;
      }

      setAnalysis(result);
    } catch {
      setMessage("Could not reach the analysis service. Please try again.");
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <section className="panel aiAnalysisPanel" aria-labelledby="ai-analysis-heading" aria-busy={isLoading}>
      <div className="cardHeader">
        <div>
          <p className="eyebrow">Case insights</p>
          <h2 id="ai-analysis-heading">AI analysis</h2>
        </div>
      </div>
      <p className="muted">Review possible causes and recommended troubleshooting steps for this case.</p>
      <div className="analysisActions">
        <button type="button" onClick={analyzeCase} disabled={isLoading}>
          {isLoading ? "Please wait..." : analysis ? "Re-analyze" : "Analyze with AI"}
        </button>
        {isLoading && (
          <span className="analysisLoading" role="status">
            <span className="analysisSpinner" aria-hidden="true" />
            Loading analysis. This may take a moment.
          </span>
        )}
      </div>

      <AnalysisError message={message} />

      {!isLoading && !analysis && !message && (
        <p className="muted">No analysis yet. Select Analyze with AI to create one.</p>
      )}

      {analysis && (
        <div className="analysisResults" aria-live="polite">
          <p className="muted">
            Last analyzed:{" "}
            <time dateTime={analysis.generated_at}>
              {new Date(analysis.generated_at).toLocaleString()}
            </time>
          </p>
          {analysis.source_model === "local" && (
            <p className="muted">This is generic guidance because an AI provider is not configured.</p>
          )}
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
