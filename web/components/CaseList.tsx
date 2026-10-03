"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import type { CaseSummary } from "@/components/CaseCard";

type Filter = "all" | "open" | "approved" | "resolved";
type PriorityFilter = "all" | "low" | "medium" | "high" | "critical";

const priorities: PriorityFilter[] = ["all", "low", "medium", "high", "critical"];

function formatDate(value?: string) {
  if (!value || Number.isNaN(Date.parse(value))) return "Recently created";
  return new Intl.DateTimeFormat("en", { month: "short", day: "numeric", year: "numeric" }).format(new Date(value));
}

export function CaseList({ cases }: { cases: CaseSummary[] }) {
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<Filter>("all");
  const [priorityFilter, setPriorityFilter] = useState<PriorityFilter>("all");
  const [sort, setSort] = useState("newest");
  const [selected, setSelected] = useState<string[]>([]);

  const visibleCases = useMemo(() => {
    const normalizedQuery = query.trim().toLowerCase();
    return cases
      .filter((item) => filter === "all" || item.status === filter)
      .filter((item) => priorityFilter === "all" || item.priority === priorityFilter)
      .filter((item) => !normalizedQuery || `${item.title} ${item.description} ${item.id}`.toLowerCase().includes(normalizedQuery))
      .sort((first, second) => sort === "oldest"
        ? new Date(first.created_at ?? 0).getTime() - new Date(second.created_at ?? 0).getTime()
        : new Date(second.created_at ?? 0).getTime() - new Date(first.created_at ?? 0).getTime());
  }, [cases, filter, priorityFilter, query, sort]);

  const allVisibleSelected = visibleCases.length > 0 && visibleCases.every((item) => selected.includes(item.id));

  function toggleCase(id: string) {
    setSelected((current) => current.includes(id) ? current.filter((item) => item !== id) : [...current, id]);
  }

  function toggleVisibleCases() {
    setSelected((current) => allVisibleSelected
      ? current.filter((id) => !visibleCases.some((item) => item.id === id))
      : [...new Set([...current, ...visibleCases.map((item) => item.id)])]);
  }

  return (
    <section className="caseWorkspace" aria-label="Case workspace">
      <div className="caseToolbar">
        <div className="searchField">
          <span aria-hidden="true">⌕</span>
          <label htmlFor="case-search">Search cases</label>
          <input id="case-search" value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Search by title, detail, or ID" />
          {query && <button className="clearSearch" type="button" onClick={() => setQuery("")} aria-label="Clear search">×</button>}
        </div>
        <label className="sortField">Priority<select value={priorityFilter} onChange={(event) => setPriorityFilter(event.target.value as PriorityFilter)}>{priorities.map((item) => <option key={item} value={item}>{item === "all" ? "All priorities" : item}</option>)}</select></label>
        <label className="sortField">Sort by<select value={sort} onChange={(event) => setSort(event.target.value)}><option value="newest">Newest first</option><option value="oldest">Oldest first</option></select></label>
      </div>

      <div className="caseFilters" role="tablist" aria-label="Filter cases by status">
        {(["all", "open", "approved", "resolved"] as Filter[]).map((item) => {
          const count = item === "all" ? cases.length : cases.filter((caseItem) => caseItem.status === item).length;
          return <button className={filter === item ? "filterTab active" : "filterTab"} key={item} type="button" role="tab" aria-selected={filter === item} onClick={() => setFilter(item)}>{item === "all" ? "All cases" : item}<span>{count}</span></button>;
        })}
      </div>

      <div className="caseListHeader"><label className="selectAll"><input type="checkbox" checked={allVisibleSelected} onChange={toggleVisibleCases} aria-label="Select visible cases" /><span>{selected.length > 0 ? `${selected.length} selected` : `${visibleCases.length} ${visibleCases.length === 1 ? "case" : "cases"}`}</span></label>{selected.length > 0 && <button className="bulkAction" type="button" onClick={() => setSelected([])}>Clear selection</button>}</div>

      {visibleCases.length > 0 ? <div className="caseList">{visibleCases.map((item) => <article className={selected.includes(item.id) ? "caseRow selected" : "caseRow"} key={item.id}>
        <input className="caseCheckbox" type="checkbox" checked={selected.includes(item.id)} onChange={() => toggleCase(item.id)} aria-label={`Select ${item.title}`} />
        <div className="caseRowMain"><div className="caseRowMeta"><span className={`status status-${item.status}`}>{item.status}</span>{item.priority && <span className={`priority priority-${item.priority}`}>{item.priority}</span>}<span className="muted">{item.id.slice(0, 8)}</span><span className="muted">{formatDate(item.created_at)}</span><span className="muted">{item.assigned_engineer ? `Assigned to ${item.assigned_engineer.name}` : "Unassigned"}</span></div><h2><Link href={`/cases/${encodeURIComponent(item.id)}`}>{item.title}</Link></h2><p>{item.description}</p></div>
        <Link className="caseOpen" href={`/cases/${encodeURIComponent(item.id)}`} aria-label={`Open ${item.title}`}>Open <span aria-hidden="true">→</span></Link>
      </article>)}</div> : <div className="empty filteredEmpty"><h2>No matching cases</h2><p>Try a different search or status filter.</p><button type="button" onClick={() => { setQuery(""); setFilter("all"); setPriorityFilter("all"); }}>Reset filters</button></div>}
    </section>
  );
}
