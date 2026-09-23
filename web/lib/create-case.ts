
export type CreateCaseInput = {
  title: string;
  summary: string;
  // TODO(SCRUM-58): add priority and other agreed fields when the API supports them.
};

export type CreatedCase = { id: string };

/** Shared connection for the starter form and the forthcoming UI. */
export async function createCase(input: CreateCaseInput): Promise<CreatedCase> {
  let response: Response;
  try {
    response = await fetch("/api/cases", {
      method: "POST",
      headers: { "content-type": "application/json" },
      // Explicit mapping keeps UI-only fields out of the API request.
      body: JSON.stringify({ title: input.title, summary: input.summary }),
    });
  } catch {
    throw new Error("Could not reach the case service. Check your connection and try again.");
  }

  if (!response.ok) {
    if (response.status === 401 || response.status === 403) {
      throw new Error("You do not have permission to create a case. Check your sign-in and try again.");
    }
    if (response.status === 422) {
      throw new Error("Check the case details: title must be 3–160 characters and summary 10–5000 characters.");
    }
    throw new Error("Could not create the case. Please try again.");
  }

  let created: unknown;
  try {
    created = await response.json();
  } catch {
    throw new Error("The server returned an unreadable response. Check the case list before trying again.");
  }
  if (
    !created || typeof created !== "object" || !("id" in created) ||
    typeof created.id !== "string" || !created.id.trim()
  ) {
    throw new Error("The server did not return a case ID. Check the case list before trying again.");
  }
  return { id: created.id };
}
