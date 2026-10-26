import { AIAnalysisPanel } from "@/components/AIAnalysisPanel";
import { CaseAssignment } from "@/components/CaseAssignment";
import { CaseEditForm } from "@/components/CaseEditForm";
import { DiagnosisPanel } from "@/components/DiagnosisPanel";
import { Timeline, type TimelineEvent } from "@/components/Timeline";
import { serviceFetch } from "@/lib/services";
import { notFound } from "next/navigation";

type Engineer = { id: string; name: string; role: string; availability: string };
type CaseDetail = { id: string; title: string; description: string; priority: string; status: string; diagnosis?: string | null; assigned_engineer?: Engineer | null; actions: TimelineEvent[] };

export default async function CaseDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  let item: CaseDetail;
  try {
    const response = await serviceFetch("case", `/cases/${id}`);
    if (response.status === 404) notFound();
    if (!response.ok) throw new Error("case service error");
    item = await response.json();
  } catch {
    notFound();
  }

  return (
    <>
      <div className="pageHeading"><div><p className="eyebrow">Case {item.id.slice(0, 8)}</p><h2>{item.title}</h2><p>{item.description}</p><p>Priority: {item.priority}</p></div></div>
      <CaseEditForm caseId={item.id} initialTitle={item.title} initialDescription={item.description} initialPriority={item.priority} initialStatus={item.status} />
      <div className="detailGrid"><div className="detailPrimary"><AIAnalysisPanel caseId={item.id} /><CaseAssignment caseId={item.id} assignedEngineer={item.assigned_engineer} /><DiagnosisPanel caseId={item.id} diagnosis={item.diagnosis} /></div><Timeline events={item.actions ?? []} /></div>
    </>
  );
}
