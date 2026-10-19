import { type CaseSummary } from "../components/CaseCard";
import { CaseList } from "../components/CaseList";
import { serviceFetch } from "../lib/services";

export const dynamic = "force-dynamic";

async function getCases(): Promise<CaseSummary[] | null> {
  try {
    const response = await serviceFetch("case", "/cases");
    if (!response.ok) return null;
    const cases: unknown = await response.json();
    if (!Array.isArray(cases) || !cases.every((item) =>
      item && typeof item === "object" &&
      typeof item.id === "string" && item.id.length > 0 &&
      typeof item.title === "string" &&
      typeof item.description === "string" &&
      typeof item.status === "string" &&
      (item.created_at === undefined || typeof item.created_at === "string")
    )) return null;
    return cases;
  } catch {
    return null;
  }
}

export default async function CasesPage() {
  const cases = await getCases();
  return (
    <>
      {cases === null ? (
        <div className="empty" role="alert">
          <h2>Could not load cases</h2>
          <p>Please try again. Your cases have not been changed.</p>
          <a href="/">Try again</a>
        </div>
      ) : (
        <>
          <section className="dashboardOverview" aria-label="Case queue overview">
            <div className="metricCard metricBurgundy">
              <strong>{cases.length}</strong>
              <span>Total cases</span>
            </div>
            <div className="metricCard metricGold">
              <strong>{cases.filter((item) => item.status === "open").length}</strong>
              <span>Open cases</span>
            </div>
            <div className="metricCard metricBlue">
              <strong>{cases.filter((item) => item.status === "resolved").length}</strong>
              <span>Resolved</span>
            </div>
            <div className="metricCard metricGold">
              <strong>{cases.filter((item) => !item.assigned_engineer).length}</strong>
              <span>Unassigned</span>
            </div>
          </section>
          <div className="queueHeading">
            <div><p className="eyebrow">Support operations</p><h2>Case queue</h2></div>
            <a className="button" href="/cases/new">Create case <span aria-hidden="true">＋</span></a>
          </div>
          {cases.length > 0
            ? <CaseList cases={cases} />
            : <div className="empty"><h2>No cases yet</h2><p>Create the first case or load the seed data.</p></div>}
        </>
      )}
    </>
  );
}
