# API contracts

The public API is exposed by Kong at `http://localhost:8080`. Internal service ports remain published for development and OpenAPI inspection.

| Public prefix | Upstream |
| --- | --- |
| `/api/auth` | Auth service `/auth` |
| `/api/cases` | Case service `/cases` |
| `/api/ai` | AI service `/` |
| `/api/knowledge` | Knowledge service `/` |
| `/api/automation` | Automation service `/` |

## Auth service — `:8005`

- `GET /health` — service status.
- `POST /auth/dev-token` — issues a one-hour opaque development token when `AUTH_MODE=development`.
- `GET /auth/me` — resolves the bearer token to its development user.
- `DELETE /auth/session` — revokes the bearer token.

Development tokens are intentionally local and in memory. Production authentication must validate Keycloak-issued tokens instead of enabling this endpoint.

## Case service — `:8001`

- `GET /health` — service status.
- `GET /cases` — list cases.
- `POST /cases` — `{ "title": string, "description": string, "priority": string }`; returns `201` case.
- `GET /cases/{id}` — case detail or `404`.
- `PATCH /cases/{id}` — partial update of `title`, `description`, `priority`, or `status`; returns `200` with the complete case, including `updated_at`. At least one field is required; null and unknown fields are rejected. See [case update workflow](case-update-workflow.md) for validation, examples, and proposed status/authorization rules that are not yet enforced.
- `POST /cases/{id}/assign` — `{ "assignee_id": string }`; persists the assignee, assignment time, and audit action; returns `case_id`, `assigned_to`, `assigned_at`, and `assigned_by`.
- `POST /cases/{id}/assign` — `{ "assignee_id": string }`; assigns an engineer from the roster, replacing any current assignment. Returns `200` with `{ "case_id", "assigned_to", "assigned_at", "assigned_by" }`. Returns `404` if the case does not exist and `422` if the assignee is missing or not an available engineer.
- `POST /cases/{id}/approve` — `{ "note": string }`; requires `x-user-role: approver|admin` and returns the approved case.

Case detail and list responses include `assigned_to` (the stored engineer ID) and `assigned_at` (the latest assignment timestamp); both are `null` for a case that has never been assigned. The existing `assigned_engineer` field supplies display details when the ID matches the demo roster. If it does not match, `assigned_engineer` is `null`, but the stored ID and timestamp are still returned.

## AI service — `:8002`

- `GET /health` — service status.
- `POST /diagnose` — `{ "case_id": string, "question": string }`; returns `{ case_id, diagnosis, sources }`.
- `POST /cases/{case_id}/analyze` — no body; reads the case from the case service, searches knowledge, and asks OpenAI (or the local fallback when `OPENAI_API_KEY` is unset) for a structured analysis. Saves each successful run, including local-fallback runs (`source_model: "local"`), to `ai_svc.analyses` before returning `200` with `{ case_id, causes: string[], recommendations: [{ step, text }], sources: string[], source_model, generated_at }`; `generated_at` is set by the database. A failed run saves nothing. Errors: `404` for a malformed or unknown case id, `502` when the provider fails or returns invalid output, `503` when the case service is unavailable or with `"Analysis could not be saved"` when the database rejects or cannot take the row, and `504` from Kong if the request exceeds its 60-second timeout. With Keycloak token checks (SCRUM-53): `401` for a missing, invalid or expired token, `403` without a ReTedAI role, and `503` with `"Authentication is unavailable"` when Keycloak's signing keys cannot be fetched.
  - **Proposed, awaiting implementation:** return `201` with the saved row's `id` and `requested_by`. The run must finish within 50 seconds (OpenAI timeout 20 seconds with 1 retry). The output is limited to 1–5 causes and 1–10 steps numbered in order, each at most 300 characters.
- `GET /cases/{case_id}/analysis` — returns the newest saved analysis for that case only, in the same shape as `POST /cases/{case_id}/analyze`, without calling the model. The case is first read from the case service as the caller. Errors: `404` with `"Case not found"` for a malformed or unknown case id, `404` with `"No analysis yet"` when the case has no saved analysis, `503` when the case service or the analysis store is unavailable, plus the same `401`/`403` token errors.

See [AI case analysis workflow](../services/ai/docs/case-analysis-workflow.md) for the communication flow, the case information sent to OpenAI, prompt-injection defences, the response format, and the full list of proposed changes.

## Knowledge service — `:8003`

- `GET /health` — service status.
- `POST /documents` — `{ "title": string, "content": string, "source_type"?: "runbook" | "past_case" | "doc", "source_ref"?: string }`; `source_type` defaults to `doc`, and `source_ref` holds the case id for a past case. Requires the `admin` role. Stores the document and its embedded chunk in `knowledge_svc` and returns `201` with `{ id, source_type, source_ref, title, content, chunks }`. Errors: `422` for invalid fields, `503` when the knowledge store is unavailable.
- `GET /search?q=...` — `q` is 1–500 characters; a document matches when its title or content contains any query word (English stemming, stop words ignored). Returns up to 10 results `{ id, type, title, snippet, content, score }`, only for documents whose `allowed_roles` include one of the caller's roles. No match, or a query of only stop words or punctuation, returns `200` with `[]`. Errors: `422` for a missing, empty or over-long `q`, `503` when the knowledge store is unavailable, plus the `401`/`403` token errors.
  - `score` combines the keyword rank of the document (`0.9 × ts_rank_cd`, title words weighted over content words) with its best chunk's vector similarity (`0.1`), rounded to 4 decimals. Results are sorted by `score` descending; ties go to runbooks, then past cases, then docs, then the most recently updated, then `id`, so the same query always returns the same order. The ranking runs in PostgreSQL, so ordering can only be verified by an `integration` test.
  - `snippet` is a `ts_headline` extract of `content` of at most 240 visible characters, cut at a word boundary and ending in `…` when shortened. It is HTML-escaped; the only markup it contains is `<mark>…</mark>` around matched words, so it is safe to render as HTML. When only the title matches, the snippet is the start of the content with no highlights.
  - `content` is the full document text, used by the AI service as context.

## Automation service — `:8004`

- `GET /health` — service status.
- `GET /actions` — safe whitelisted actions.
- `POST /executions` — `{ "action": string, "target_container": string }`; returns an audit record. Default status is `dry-run`.
- `GET /executions` — in-memory execution audit list.

FastAPI publishes interactive OpenAPI documentation at `/docs` on each service port.
