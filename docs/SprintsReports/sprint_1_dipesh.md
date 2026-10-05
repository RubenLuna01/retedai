# Sprint 1 Contributions: Dipesh Pandit

## Summary

This document records the commits authored by **Dipesh Pandit** during Sprint 1. Commits appear under two Git identities:

- `dipeshpandit12 <panditdipesh12@gmail.com>` / `<rab347@txstate.edu>`
- `Dipesh Pandit <rab347@txstate.edu>`

Sprint 1 work covered three areas:

1. **Project foundation:** README, user stories, project image, research, and the full multi-service starter codebase.
2. **Case service API:** case creation, case update, case list filters, and case assignment endpoints in FastAPI.
3. **Pull request merges:** PR #3 (SCRUM-64) and PR #7 (SCRUM-27), both approved by Diwas Pandit.

## Commit log

| Date | Commit | Jira | Message |
| --- | --- | --- | --- |
| 2026-09-11 | `2aab1d0` | — | feat: add image for reTedAI |
| 2026-09-11 | `dbd6473` | — | docs: update README based on assignment rubric |
| 2026-09-15 | `bd5a292` | — | docs: add user stories to README features section |
| 2026-09-21 | `d9d18cb` | — | feat: research and starter code for the project |
| 2026-09-23 | `217cf89` | [SCRUM-59](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-59) | index on SCRUM-59-task-3-create-a-fastapi-endpoin (stash: staged `main.py` and `schemas.py` changes) |
| 2026-09-23 | `8b11365` | [SCRUM-59](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-59) | On SCRUM-59-task-3-create-a-fastapi-endpoin: auto stash before checking out `origin/SCRUM-59-task-3-create-a-fastapi-endpoin` |
| 2026-09-23 | `a20be5a` | [SCRUM-59](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-59) | feat(case): add support case creation endpoint |
| 2026-09-24 | `c235727` | [SCRUM-18](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-18) | feat(case): add support case update endpoint |
| 2026-09-24 | `696a044` | [SCRUM-64](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-64) | feat(case): add status and priority filters to case list |
| 2026-09-27 | `8cce3bd` | [SCRUM-64](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-64) | Merged PR #3: SCRUM-64 task 3, create the FastAPI endpoint |
| 2026-09-27 | `ba3c28d` | [SCRUM-27](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-27) | feat(case): add case assignment endpoint |
| 2026-09-27 | `08b9f4c` | [SCRUM-27](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-27) | Merged PR #7: SCRUM-27 task 2, implement the FastAPI endpoint |

That is 12 commits across both identities: 8 authored commits, 2 stash commits (`217cf89`, `8b11365`) created while switching to the SCRUM-59 branch, and 2 PR merges.

## Contribution details

### Project foundation

**`2aab1d0` feat: add image for reTedAI.** Adds the project banner image `ReTedAI.jpg`.

**`dbd6473` docs: update README based on assignment rubric.** Restructures `README.md` to match the course assignment rubric (94 insertions, 20 deletions).

**`bd5a292` docs: add user stories to README features section.** Adds the project user stories to the README features section.

**`d9d18cb` feat: research and starter code for the project.** Establishes the full repository foundation: 102 files and about 3,400 lines. It includes:

- **Research and documentation:** `docs/Research.md`, `docs/architecture.md`, `docs/api-contracts.md`, `docs/docker-development.md`, `docs/demo-script.md`, and the `CLAUDE.md` repository guide.
- **Infrastructure:**
  - `docker-compose.yml` for the full stack (PostgreSQL with pgvector, RabbitMQ, five services, web, and Kong)
  - `gateway/kong.yml` as the DB-less API gateway
  - `.env.example`
  - the CI workflow
  - `scripts/smoke_test.py`
- **Database:** schema and extension init scripts in `db/init/`, plus seed data and runbooks in `db/seed/`.
- **Python services:** scaffolding for `auth`, `case`, `ai`, `knowledge`, and `automation`, each with a Dockerfile, FastAPI app, requirements, and a pytest suite.
- **Web:** the Next.js App Router application with case, knowledge, and auth pages, `app/api/` development fallback routes, and shared components.

### Case service API

All four endpoints live in [services/case/app/main.py](../../services/case/app/main.py).

#### `a20be5a`: Create a support case (SCRUM-59)

`POST /cases`

- Adds `CreateCasePayload`:
  - `title`: 3–160 characters
  - `description`: 10–5000 characters
  - `priority`: one of `low | medium | high | critical`
  - Unknown fields are rejected and whitespace is stripped.
- Returns `201 Created` with a `Location: /cases/{id}` header.
- Documents `422` for missing or invalid input in OpenAPI.

#### `c235727`: Update a support case (SCRUM-18)

`PATCH /cases/{case_id}`

- Adds `UpdateCasePayload` for partial updates of `title`, `description`, `priority`, and `status`.
- A model validator requires at least one field and rejects explicit `null` values.
- Adds `parse_case_id()`, so a malformed UUID returns `404 Case not found`.
- Updates the case and `updated_at`, then writes a `case.updated: <fields>` audit row to `case_svc.case_actions`. Both writes happen in one transaction.

#### `696a044`: Filter the case list (SCRUM-64)

`GET /cases?status=&priority=`

- Adds optional `status` (1–32 characters) and `priority` (`low | medium | high | critical`) query filters.
- Returns all cases when no filter is given.
- Merged through PR #3.

#### `ba3c28d`: Assign a support case (SCRUM-27)

`POST /cases/{case_id}/assign`

- Adds `AssignCaseRequest` with `assignee_id` (1–220 characters; unknown fields are rejected).
- Adds `AssignCaseResponse` with `case_id`, `assigned_to`, `assigned_at`, and `assigned_by`.
- Sets `assigned_to`, `assigned_at`, and `updated_at`, then writes a `case.assigned: <assignee>` audit action. Both writes happen in one transaction.
- Returns `404` for an unknown case and `422` for invalid input.
- Bumps the case service version to `0.3.0` and documents the route in [api-contracts.md](../api-contracts.md).
- Merged through PR #7.

## Current status

All four endpoints are still present in the current `case` branch. Teammates built on them later:

- SCRUM-28: PostgreSQL assignment storage
- SCRUM-30: engineer validation on the assign route, plus assignment tests
- SCRUM-19: `CaseRepository.update()`
- SCRUM-21 and SCRUM-66: tests for case update and case list filters

On 2026-10-04, the full Docker Compose stack was run on the `case` branch at `ecfdb99`:

- All 9 containers were healthy.
- All service test suites passed (case service: 146 passed, 7 skipped while waiting on SCRUM-60).
- `scripts/smoke_test.py` passed through Kong: create, get, and approve a case, then search knowledge.
