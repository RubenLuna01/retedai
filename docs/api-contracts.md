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

## Knowledge service — `:8003`

- `GET /health` — service status.
- `POST /documents` — `{ "title": string, "content": string }`; embeds and stores a document.
- `GET /search?q=...` — ranked results with `id`, `title`, `content`, and `score`.

## Automation service — `:8004`

- `GET /health` — service status.
- `GET /actions` — safe whitelisted actions.
- `POST /executions` — `{ "action": string, "target_container": string }`; returns an audit record. Default status is `dry-run`.
- `GET /executions` — in-memory execution audit list.

FastAPI publishes interactive OpenAPI documentation at `/docs` on each service port.
