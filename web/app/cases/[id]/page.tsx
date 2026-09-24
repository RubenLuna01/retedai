<<<<<<< HEAD
<<<<<<< HEAD
import { CaseAssignment } from "@/components/CaseAssignment";
=======
import { CaseEditForm } from "@/components/CaseEditForm";
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
import { CaseAssignment } from "@/components/CaseAssignment";
>>>>>>> SCRUM-29-task---4-implement-the-react-case
import { DiagnosisPanel } from "@/components/DiagnosisPanel";
import { Timeline, type TimelineEvent } from "@/components/Timeline";
import { serviceFetch } from "@/lib/services";
import { notFound } from "next/navigation";

<<<<<<< HEAD
<<<<<<< HEAD
type Engineer = { id: string; name: string; role: string; availability: string };
type CaseDetail = { id: string; title: string; summary: string; status: string; diagnosis?: string | null; assigned_engineer?: Engineer | null; actions: TimelineEvent[] };
=======
type CaseDetail = { id: string; title: string; summary: string; status: string; priority?: string; diagnosis?: string | null; actions: TimelineEvent[] };
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
type Engineer = { id: string; name: string; role: string; availability: string };
type CaseDetail = { id: string; title: string; summary: string; status: string; diagnosis?: string | null; assigned_engineer?: Engineer | null; actions: TimelineEvent[] };
>>>>>>> SCRUM-29-task---4-implement-the-react-case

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
      <div className="pageHeading"><div><p className="eyebrow">Case {item.id.slice(0, 8)}</p><h1>{item.title}</h1><p>{item.summary}</p></div></div>
<<<<<<< HEAD
<<<<<<< HEAD
      <div className="detailGrid"><div className="detailPrimary"><CaseAssignment caseId={item.id} assignedEngineer={item.assigned_engineer} /><DiagnosisPanel caseId={item.id} diagnosis={item.diagnosis} /></div><Timeline events={item.actions ?? []} /></div>
=======
      <CaseEditForm caseId={item.id} initialTitle={item.title} initialSummary={item.summary} initialPriority={item.priority ?? "medium"} initialStatus={item.status} />
      <div className="detailGrid"><DiagnosisPanel caseId={item.id} diagnosis={item.diagnosis} /><Timeline events={item.actions ?? []} /></div>
>>>>>>> SCRUM-20-task---4-implement-the-react-case-update
=======
      <div className="detailGrid"><div className="detailPrimary"><CaseAssignment caseId={item.id} assignedEngineer={item.assigned_engineer} /><DiagnosisPanel caseId={item.id} diagnosis={item.diagnosis} /></div><Timeline events={item.actions ?? []} /></div>
>>>>>>> SCRUM-29-task---4-implement-the-react-case
    </>
  );
}
