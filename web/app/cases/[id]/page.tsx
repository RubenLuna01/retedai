"use client";

import { useEffect, useState } from "react";
import { useParams } from "next/navigation";

import { CaseAssignment } from "@/components/CaseAssignment";
import { CaseEditForm } from "@/components/CaseEditForm";
import { DiagnosisPanel } from "@/components/DiagnosisPanel";
import { Timeline, type TimelineEvent } from "@/components/Timeline";
import { authenticatedFetch } from "@/lib/authenticated-fetch";

type Engineer = { id: string; name: string; role: string; availability: string };
type CaseDetail = { id: string; title: string; description: string; priority: string; status: string; diagnosis?: string | null; assigned_engineer?: Engineer | null; actions: TimelineEvent[] };

export default function CaseDetailPage() {
  const { id } = useParams<{ id: string }>();
  const [item, setItem] = useState<CaseDetail | null>(null);
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    let active = true;
    setItem(null);
    setFailed(false);
    void authenticatedFetch(`/api/cases/${encodeURIComponent(id)}`)
      .then(async (response) => {
        if (!response.ok) throw new Error("case service error");
        return response.json() as Promise<CaseDetail>;
      })
      .then((loaded) => { if (active) setItem(loaded); })
      .catch(() => { if (active) setFailed(true); });
    return () => { active = false; };
  }, [id]);

  if (failed) {
    return (
      <div className="empty" role="alert">
        <h2>Could not load this case</h2>
        <p>The case may not exist or may be temporarily unavailable.</p>
        <a href="/">Back to cases</a>
      </div>
    );
  }
  if (!item) return <p aria-live="polite">Loading case…</p>;

  return (
    <>
      <div className="pageHeading"><div><p className="eyebrow">Case {item.id.slice(0, 8)}</p><h2>{item.title}</h2><p>{item.description}</p><p>Priority: {item.priority}</p></div></div>
      <CaseEditForm caseId={item.id} initialTitle={item.title} initialDescription={item.description} initialPriority={item.priority} initialStatus={item.status} />
      <div className="detailGrid"><div className="detailPrimary"><CaseAssignment caseId={item.id} assignedEngineer={item.assigned_engineer} /><DiagnosisPanel caseId={item.id} diagnosis={item.diagnosis} /></div><Timeline events={item.actions ?? []} /></div>
    </>
  );
}
