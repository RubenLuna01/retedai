"use client";

import Link from "next/link";
import { type FormEvent, useState } from "react";

export default function NewCasePage() {
  const [error, setError] = useState("");
  const [confirmation, setConfirmation] = useState("");
  const [createdId, setCreatedId] = useState("");
  const [submitting, setSubmitting] = useState(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    const title = String(form.get("title") ?? "").trim();
    const description = String(form.get("description") ?? "").trim();
    const priority = String(form.get("priority") ?? "").trim();
    if (title.length < 3 || description.length < 10 || !priority) {
      setError("Title, description, and priority are required.");
      return;
    }
    setError("");
    setSubmitting(true);
    const response = await fetch("/api/cases", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({
        title,
        description,
        priority,
      }),
    });
    if (!response.ok) {
      setSubmitting(false);
      setError("Could not create the case.");
      return;
    }
    const created = await response.json();
    setCreatedId(created.id);
    setConfirmation(`Case ${created.id} created successfully.`);
  }

  return (
    <section className="formPage">
      <p className="eyebrow">New investigation</p><h1>Create a case</h1>
      <form onSubmit={submit} noValidate>
        <label>Title<input name="title" required minLength={3} /></label>
        <label>Description<textarea name="description" required minLength={10} rows={7} /></label>
        <label>Priority<select name="priority" required defaultValue="">
          <option value="" disabled>Select priority</option>
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
          <option value="critical">Critical</option>
        </select></label>
        <button type="submit" disabled={submitting}>{submitting ? "Creating..." : "Create case"}</button>
        {error && <p className="error" role="alert">{error}</p>}
        {confirmation && <p role="status">{confirmation} <Link href={`/cases/${createdId}`}>Open case</Link></p>}
      </form>
    </section>
  );
}
