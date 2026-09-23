"use client";

import { useRouter } from "next/navigation";
import { type FormEvent, useRef, useState } from "react";
import { createCase } from "@/lib/create-case";

export default function NewCasePage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const requestPending = useRef(false);

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (requestPending.current) return;
    const form = new FormData(event.currentTarget);
    requestPending.current = true;
    setIsSubmitting(true);
    setError("");
    try {
      // UI handoff: map Widyane's final form values to this API input.
      const created = await createCase({
        title: String(form.get("title") ?? ""),
        summary: String(form.get("summary") ?? ""),
      });
      router.push(`/cases/${encodeURIComponent(created.id)}`);
      // Keep submission locked until navigation replaces this page.
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Could not create the case.");
      requestPending.current = false;
      setIsSubmitting(false);
    }
  }

  return (
    <section className="formPage">
      <p className="eyebrow">New investigation</p><h1>Create a case</h1>
      {/* UI placeholder: retain this starter markup until Widyane's design is ready. */}
      <form onSubmit={submit} aria-busy={isSubmitting}>
        <label>Title<input name="title" required minLength={3} maxLength={160} /></label>
        <label>Summary<textarea name="summary" required minLength={10} maxLength={5000} rows={7} /></label>
        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Creating case…" : "Create case"}
        </button>
        {error && <p className="error" role="alert">{error}</p>}
      </form>
    </section>
  );
}
