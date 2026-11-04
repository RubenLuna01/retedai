import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AIAnalysisPanel } from "../components/AIAnalysisPanel";

const CASE_ID = "3f1d9b6e-0f7c-4a51-9a2e-1c0b8f6d2a44";
const ANALYZE_URL = `/api/ai/cases/${CASE_ID}/analyze`;

let fetchMock: ReturnType<typeof vi.fn>;

beforeEach(() => {
  fetchMock = vi.fn();
  vi.stubGlobal("fetch", fetchMock);
});

describe("AI analysis panel (SCRUM-41)", () => {
  it("clicking Analyze posts to the case analysis endpoint", async () => {
    fetchMock.mockResolvedValue(
      Response.json({
        case_id: CASE_ID,
        causes: ["A recent deployment changed a dependency."],
        recommendations: [{ step: 1, text: "Review the latest deployment." }],
        sources: [],
        source_model: "test-model",
        generated_at: "2026-01-01T00:00:00Z",
      }),
    );
    render(<AIAnalysisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(fetchMock).toHaveBeenCalledWith(ANALYZE_URL, { method: "POST" });
  });

  it("displays returned causes and troubleshooting steps", async () => {
    fetchMock.mockResolvedValue(
      Response.json({
        case_id: CASE_ID,
        causes: [
          "A recent deployment changed a dependency.",
          "The upstream service is unavailable.",
        ],
        recommendations: [
          { step: 1, text: "Review the latest deployment." },
          { step: 2, text: "Check upstream service health." },
        ],
        sources: ["runbook-1"],
        source_model: "test-model",
        generated_at: "2026-01-01T00:00:00Z",
      }),
    );
    render(<AIAnalysisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(await screen.findByText("A recent deployment changed a dependency.")).toBeInTheDocument();
    expect(screen.getByText("The upstream service is unavailable.")).toBeInTheDocument();
    expect(screen.getByText("Review the latest deployment.")).toBeInTheDocument();
    expect(screen.getByText("Check upstream service health.")).toBeInTheDocument();
  });

  it("displays a safe error when analysis fails", async () => {
    fetchMock.mockResolvedValue(
      Response.json(
        { detail: "AI analysis is currently unavailable" },
        { status: 502 },
      ),
    );
    render(<AIAnalysisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(await screen.findByRole("alert")).toHaveTextContent(
      "AI analysis is currently unavailable",
    );
    expect(screen.queryByText(/provider internals/)).not.toBeInTheDocument();
  });
});
