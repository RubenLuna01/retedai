"use client";

import { authenticatedFetch } from "@/lib/authenticated-fetch";

import { useEffect, useState } from "react";

export function DiagnosisPanel({
  caseId,
  diagnosis,
  initialStatus,
}: {
  caseId: string;
  diagnosis?: string | null;
  initialStatus: string;
}) {
  const [status, setStatus] = useState(initialStatus);
  const [isApproving, setIsApproving] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    setStatus(initialStatus);
  }, [initialStatus]);

  async function approve() {
    setIsApproving(true);
    setMessage("Approving…");
    try {
      const response = await authenticatedFetch(`/api/cases/${caseId}/approve`, {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ note: "Approved from case detail" }),
      });
      if (!response.ok) {
        setMessage("Approval failed. Check the case service.");
        return;
      }
      setStatus("approved");
      setMessage("Case approved.");
    } catch {
      setMessage("Could not reach the case service. Please try again.");
    } finally {
      setIsApproving(false);
    }
  }

  return (
    <section className="panel" aria-labelledby="case-diagnosis-heading">
      <div className="cardHeader">
        <h2 id="case-diagnosis-heading">Case diagnosis</h2>
        <span className={`status status-${status}`}>{status}</span>
      </div>
      <p>{diagnosis ?? "No diagnosis has been generated yet."}</p>
      <p className="muted">
        This action approves the case and records the approval. It does not approve or execute AI recommendations.
      </p>
      <button onClick={approve} type="button" disabled={status === "approved" || isApproving}>
        {isApproving ? "Approving case…" : "Approve this case"}
      </button>
      {message && <p className="muted" role="status">{message}</p>}
    </section>
  );
}
