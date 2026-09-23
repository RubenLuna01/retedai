# SCRUM-58: Create Case connection handoff

This is an integration scaffold, not the finished Create Case UI or the completed
user story. The existing starter form is a temporary consumer of the connection.

## What is connected

`web/lib/create-case.ts` exposes `createCase({ title, summary })` and returns the
server-generated `{ id }`. It calls the real relative `POST /api/cases` endpoint;
there is no fake success response or direct browser-to-database connection.

In Compose, Kong forwards this request to the case service. In direct Next.js
development, `web/app/api/cases/route.ts` forwards it using the existing server-side
session headers and `CASE_SERVICE_URL`. These routes already exist and are unchanged.

The starter page prevents repeat submissions, preserves input on failure, displays
connection/API errors, and opens the created case after a valid response. An
unreadable success response or missing ID prompts the user to check the case list
before retrying, because the server may already have saved the case.

## Teammate handoff points

- **Widyane / SCRUM-57:** replace the marked starter form markup with the agreed
  design. Keep the `title` and `summary` field names for the existing submit handler,
  or adapt its input mapping. A UI label of “Description” can still map to `summary`.
  Keep the pending/error state connected to the final UI.
- **Dipesh / SCRUM-59:** the current request accepts only `title` (3–160 characters)
  and `summary` (10–5000). Agree on priority and any additional fields, then update
  `CreateCaseInput`, its explicit request mapping, validation text, and the form
  together. Category/requester are not assumed to be supported yet. The response
  must contain a non-empty string `id`.
- **Smith / SCRUM-60:** PostgreSQL persistence belongs behind the case API. This
  branch's existing case repository is still in memory. Persistence must be verified
  after the database work is integrated.
- **Diwas / SCRUM-67:** bring in the existing Vitest form tests through the team's
  agreed branch workflow. Expected-failure tests for missing fields and success
  confirmation remain unfinished; update the pending-button test to normal passing
  coverage when integrating it, and account for the button's loading label.

## Remaining before the full task is complete

Integrate the final UI and agreed API fields, add the designed success confirmation,
and run the form tests plus an end-to-end create/retrieve check against the integrated
API and PostgreSQL. This scaffold does not establish that persistence works.

## Check the connection without running services

With Node 22.18+ installed, run from `web/`:

```sh
node --test tests/create-case-connection.test.mjs
```

These dependency-free checks mock HTTP responses and cover request mapping,
authorization/validation/server errors, network failures, and malformed success
responses. They do not replace the teammate's React tests or a full-stack check.
