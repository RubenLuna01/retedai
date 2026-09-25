"use client";

import { useRouter } from "next/navigation";
import { type FormEvent, useState } from "react";

export default function NewCasePage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [summaryLength, setSummaryLength] = useState(0);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError("");
    setIsSubmitting(true);
    const form = new FormData(event.currentTarget);
    try {
      const response = await fetch("/api/cases", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({
          title: String(form.get("title") ?? "").trim(),
          description: String(form.get("description") ?? "").trim(),
          priority: form.get("priority"),
        }),
      });
      if (!response.ok) {
        setError("We could not create this case. Check the details and try again.");
        return;
      }
      const created = await response.json();
      router.push(`/cases/${created.id}`);
    } catch {
      setError("The service is unavailable right now. Your details are still on this page.");
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <section className="caseCreatePage">
      <div className="caseCreateIntro">
        <a className="backLink" href="/">Back to cases</a>
        <p className="eyebrow">New investigation</p>
        <h1>Bring an issue into focus.</h1>
        <p className="introCopy">Tell us what is happening and the support team will organize the next best step.</p>
        <ol className="progressSteps" aria-label="Case creation progress">
          <li className="active"><span>1</span><div><strong>Describe</strong><small>What needs attention?</small></div></li>
          <li><span>2</span><div><strong>Diagnose</strong><small>Review the AI findings</small></div></li>
          <li><span>3</span><div><strong>Resolve</strong><small>Approve the next action</small></div></li>
        </ol>
      </div>

      <div className="caseCreateLayout">
        <form className="caseForm" onSubmit={submit}>
          <div className="formSection">
            <div className="sectionHeading"><span className="sectionNumber">01</span><div><h2>Start with the headline</h2><p>A short title helps everyone scan the queue.</p></div></div>
            <label htmlFor="title">Case title <span>Required</span></label>
            <input id="title" name="title" required minLength={3} maxLength={160} placeholder="e.g. Production API is returning 500 errors" autoFocus />
          </div>

          <div className="formSection">
            <div className="sectionHeading"><span className="sectionNumber">02</span><div><h2>Add the useful context</h2><p>Include symptoms, timing, and what you have already tried.</p></div></div>
            <label htmlFor="description">What is happening? <span>Required</span></label>
            <textarea id="description" name="description" required minLength={10} maxLength={5000} rows={8} placeholder="Describe the impact, when it started, and any clues that might help us investigate..." onChange={(event) => setSummaryLength(event.target.value.length)} />
            <div className="fieldMeta"><span>Tip: mention the affected service, users, and any recent changes.</span><span>{summaryLength}/5000</span></div>
          </div>

          <div className="formSection optionalSection">
            <div className="sectionHeading"><span className="sectionNumber">03</span><div><h2>Set the initial signal</h2><p>These details help frame the investigation.</p></div></div>
            <fieldset>
              <legend>Issue type</legend>
              <div className="choiceGrid">
                <label className="choice"><input type="radio" name="issueType" value="incident" defaultChecked /><span>Incident<small>Something is broken</small></span></label>
                <label className="choice"><input type="radio" name="issueType" value="request" /><span>Request<small>Something is needed</small></span></label>
                <label className="choice"><input type="radio" name="issueType" value="question" /><span>Question<small>Something is unclear</small></span></label>
              </div>
            </fieldset>
            <fieldset>
              <legend>Priority</legend>
              <div className="impactChoices"><label><input type="radio" name="priority" value="low" /><span>Low</span></label><label><input type="radio" name="priority" value="medium" defaultChecked /><span>Medium</span></label><label><input type="radio" name="priority" value="high" /><span>High</span></label><label><input type="radio" name="priority" value="critical" /><span>Critical</span></label></div>
            </fieldset>
          </div>

          {error && <p className="error" role="alert">{error}</p>}
          <div className="formActions"><a className="button buttonQuiet" href="/">Cancel</a><button type="submit" disabled={isSubmitting}>{isSubmitting ? "Creating case..." : "Create case"}<span aria-hidden="true"> →</span></button></div>
        </form>

        <aside className="createAside">
          <div className="asideNote"><span className="asideIcon" aria-hidden="true">i</span><div><h2>Good cases move faster</h2><p>The more specific your first description, the more useful the diagnosis will be.</p></div></div>
          <div className="asideChecklist"><p className="eyebrow">A strong starting point</p><ul><li>What is the user seeing?</li><li>When did it begin?</li><li>Who or what is affected?</li></ul></div>
          <p className="privacyNote">You can add comments, evidence, and approvals after the case is created.</p>
        </aside>
      </div>
    </section>
  );
}
