import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { DiagnosisPanel } from "../components/DiagnosisPanel";

const CASE_ID = "3f1d9b6e-0f7c-4a51-9a2e-1c0b8f6d2a44";
const ANALYZE_URL = `/api/ai/cases/${CASE_ID}/analyze`;

let fetchMock: ReturnType<typeof vi.fn>;

beforeEach(() => {
  fetchMock = vi.fn();
  vi.stubGlobal("fetch", fetchMock);
});

describe("DiagnosisPanel analysis (SCRUM-41)", () => {
  // Remove .fails when the Analyze feature lands.
  it.fails("PENDING: clicking Analyze posts to the case analysis endpoint", async () => {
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
    render(<DiagnosisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(fetchMock).toHaveBeenCalledWith(ANALYZE_URL, { method: "POST" });
  });

  it.fails("PENDING: displays returned causes and troubleshooting steps", async () => {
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
    render(<DiagnosisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(await screen.findByText("A recent deployment changed a dependency.")).toBeInTheDocument();
    expect(screen.getByText("The upstream service is unavailable.")).toBeInTheDocument();
    expect(screen.getByText("Review the latest deployment.")).toBeInTheDocument();
    expect(screen.getByText("Check upstream service health.")).toBeInTheDocument();
  });

  it.fails("PENDING: displays a safe error when analysis fails", async () => {
    fetchMock.mockResolvedValue(
      Response.json({ detail: "provider internals" }, { status: 502 }),
    );
    render(<DiagnosisPanel caseId={CASE_ID} />);
    const user = userEvent.setup();

    await user.click(screen.getByRole("button", { name: /analyze/i }));

    expect(await screen.findByRole("status")).toHaveTextContent(/analysis failed|unavailable/i);
    expect(screen.queryByText(/provider internals/)).not.toBeInTheDocument();
  });
});
