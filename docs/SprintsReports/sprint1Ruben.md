# Sprint 1 Contribution Report — Ruben Luna

**Project:** reTedAI  
**Report date:** October 4, 2026

## My contributions

During this sprint, I worked on connecting the case interface to the backend and keeping the data consistent across the frontend, API, and PostgreSQL repository. I also documented how case updates should work and improved how persisted assignment information is returned. My contributions cover four Jira tasks: SCRUM-17, SCRUM-28, SCRUM-58, and SCRUM-63.

The links below identify my work in Bitbucket. SCRUM-17's title comes from the existing workflow document; the other titles are readable versions of their task branch names and should be checked against Jira's exact wording before submission.

I connected the Create Case form and case list to the backend, integrated the team's existing PostgreSQL persistence, added persisted assignment fields to case responses, and documented the case update workflow and validation rules.

| Jira task | Task branch | Bitbucket evidence |
| --- | --- | --- |
| [SCRUM-17 — Re-evaluate the Case Update Workflow and Validation Rules](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-17) | [SCRUM-17-task--1-re-evaluate-the-case-workflow-validation-rules](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-17-task--1-re-evaluate-the-case-workflow-validation-rules/) | [Workflow document commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/313dd10e5d1126452723dec6cccf28efa001486a), [PR #21](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/21) |
| [SCRUM-28 — Implement PostgreSQL Case Assignment Storage](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-28) | [SCRUM-28-task---3-implement-postgresql-case-assignment-strorage](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-28-task---3-implement-postgresql-case-assignment-strorage/) | [Persisted assignment response commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f37c91a9ec04d9ff9b934436e0fc89d966a05a20), [merge into case](https://bitbucket.org/cs3398-luna-f26/retedai/commits/a6f2605724c3098da927f40f4988917540a37235) |
| [SCRUM-58 — Implement Create Case Form](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-58) | [SCRUM-58-task-2-implement-create-case-form](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-58-task-2-implement-create-case-form/) | [Form integration commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/55147f162275ee6bb9416d5015b076f25b32d8d7), [PR #4](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/4) |
| [SCRUM-63 — Implement the Case List React/API Connection](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-63) | [SCRUM-63-task-2-implement-the-case-list-react-api-connection](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-63-task-2-implement-the-case-list-react-api-connection/) | [List integration commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/02fe45519fdb3e6b9cdc6b049389a91a8e502ed6), [merge into case](https://bitbucket.org/cs3398-luna-f26/retedai/commits/7938d619cf98686b9c9e3b1f482e2d5be26a67ac) |

The four tasks are integrated into `case`. As of October 4, 2026, the fetched remote history does not include these changes in `dev` or `main`. The demo-branch requirement is satisfied only if the team designates `case` as its demo branch; otherwise, promotion through reviewed PRs is still required. Jira Done status must also be checked in Jira before submission.

For the next sprint, the team's goal is to add or extend user management and the AI help service and refactor the code for better architecture. My planned contribution is to help connect these services to the case workflow, improve separation between API handling and persistence, and add integration and permission tests as tasks are assigned.

The sections below provide additional commits, implementation details, testing evidence, and next steps.

### SCRUM-17 — Re-evaluate the Case Update Workflow and Validation Rules

- **Jira:** [SCRUM-17](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-17)
- **Branch:** [SCRUM-17-task--1-re-evaluate-the-case-workflow-validation-rules](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-17-task--1-re-evaluate-the-case-workflow-validation-rules/)
- **Commits:** [Document the partial-update endpoint](https://bitbucket.org/cs3398-luna-f26/retedai/commits/e7f1478c12266b63b505e5d3c18231e73cb114ad), [revise the workflow and validation design](https://bitbucket.org/cs3398-luna-f26/retedai/commits/313dd10e5d1126452723dec6cccf28efa001486a).
- **Integration:** [Merged PR #21](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/21), included in `case`.
- **Content:** [Case update workflow document](https://bitbucket.org/cs3398-luna-f26/retedai/src/313dd10e5d1126452723dec6cccf28efa001486a/docs/case-update-workflow.md).

I documented the editable fields, validation rules, partial-update request, response handling, timestamps, and audit behavior. I also identified gaps between the existing implementation and the proposed workflow, including status restrictions and verified permissions. This task produced a design and implementation handoff; it does not claim that all proposed behavior has been implemented.

### SCRUM-28 — Implement PostgreSQL Case Assignment Storage

- **Jira:** [SCRUM-28](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-28)
- **Branch:** [SCRUM-28-task---3-implement-postgresql-case-assignment-strorage](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-28-task---3-implement-postgresql-case-assignment-strorage/).
- **Commits:** [Return persisted assignment details](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f37c91a9ec04d9ff9b934436e0fc89d966a05a20), [clarify the assignment API contract](https://bitbucket.org/cs3398-luna-f26/retedai/commits/89e2d774e31750060e1539fb777635d3e2d6587c).
- **Integration:** [Task merge into case](https://bitbucket.org/cs3398-luna-f26/retedai/commits/a6f2605724c3098da927f40f4988917540a37235).
- **Content:** [Repository mapping](https://bitbucket.org/cs3398-luna-f26/retedai/src/f37c91a9ec04d9ff9b934436e0fc89d966a05a20/services/case/app/db.py), [case model](https://bitbucket.org/cs3398-luna-f26/retedai/src/f37c91a9ec04d9ff9b934436e0fc89d966a05a20/services/case/app/models.py).

My specific contribution was to expose the saved `assigned_to` and `assigned_at` values in case detail and list responses. I preserved `assigned_engineer` for compatibility with the existing interface. This lets the API retain the stored assignment ID and time even if that ID is not found in the current demo engineer roster. I also documented the contract. The assignment interface and assignment endpoint include work from other team members.

### SCRUM-58 — Implement Create Case Form

- **Jira:** [SCRUM-58](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-58)
- **Branch:** [SCRUM-58-task-2-implement-create-case-form](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-58-task-2-implement-create-case-form/).
- **Commits:** [Create the API helper](https://bitbucket.org/cs3398-luna-f26/retedai/commits/842acadeee4b438194f4fcb61402f591434d2f2c), [connect the form and submission state](https://bitbucket.org/cs3398-luna-f26/retedai/commits/d54c03ac8a5a6451d43bf025c8c065bd17b2142e), [add connection tests](https://bitbucket.org/cs3398-luna-f26/retedai/commits/85abebfbc3c005fab9c90a3f9ca43e45fb2b308c), [integrate PostgreSQL persistence](https://bitbucket.org/cs3398-luna-f26/retedai/commits/867deba766e5f0409c9a1d7a719f329cc24574fb), [integrate the form design](https://bitbucket.org/cs3398-luna-f26/retedai/commits/55147f162275ee6bb9416d5015b076f25b32d8d7), [integrate backend tests](https://bitbucket.org/cs3398-luna-f26/retedai/commits/51cf824810eed717f2c9ce6472419ebb2eb35d65), [update documentation](https://bitbucket.org/cs3398-luna-f26/retedai/commits/2f0fac8e45ab70b3a3875515ddbdc9fdd78d7739).
- **Integration:** [Merged PR #4](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/4), included in `case`.
- **Content:** [API helper](https://bitbucket.org/cs3398-luna-f26/retedai/src/55147f162275ee6bb9416d5015b076f25b32d8d7/web/lib/create-case.ts), [Create Case page](https://bitbucket.org/cs3398-luna-f26/retedai/src/55147f162275ee6bb9416d5015b076f25b32d8d7/web/app/cases/new/page.tsx), [integration document](https://bitbucket.org/cs3398-luna-f26/retedai/src/2f0fac8e45ab70b3a3875515ddbdc9fdd78d7739/docs/create-case-integration.md).

I implemented the reusable API connection and connected it to Widyane's form design. I aligned the submitted fields with the backend's `title`, `description`, and `priority` contract, handled submission errors, and kept duplicate-submit protection. I integrated Smith's existing database-backed repository and matching backend tests rather than claiming that persistence code as entirely my own. The unsupported Issue type field remains disabled until the backend supports it.

### SCRUM-63 — Implement the Case List React/API Connection

- **Jira:** [SCRUM-63](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-63)
- **Branch:** [SCRUM-63-task-2-implement-the-case-list-react-api-connection](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-63-task-2-implement-the-case-list-react-api-connection/).
- **Commits:** [Load API data and handle errors](https://bitbucket.org/cs3398-luna-f26/retedai/commits/02fe45519fdb3e6b9cdc6b049389a91a8e502ed6), [add case-list integration tests](https://bitbucket.org/cs3398-luna-f26/retedai/commits/781fdb83a4b2c73a70fda08978cd149b20b9899b), [document the implementation](https://bitbucket.org/cs3398-luna-f26/retedai/commits/bbd1946d985a886c401c79a26ad787ccbc81bde6).
- **Integration:** [Task merge into case](https://bitbucket.org/cs3398-luna-f26/retedai/commits/7938d619cf98686b9c9e3b1f482e2d5be26a67ac).
- **Content:** [Cases page](https://bitbucket.org/cs3398-luna-f26/retedai/src/02fe45519fdb3e6b9cdc6b049389a91a8e502ed6/web/app/page.tsx), [integration tests](https://bitbucket.org/cs3398-luna-f26/retedai/src/781fdb83a4b2c73a70fda08978cd149b20b9899b/web/__tests__/case-list-integration.test.tsx), [integration document](https://bitbucket.org/cs3398-luna-f26/retedai/src/bbd1946d985a886c401c79a26ad787ccbc81bde6/docs/case-list-integration.md).

I connected the existing Cases page to the case service and passed the returned records into Widyane's list component. I changed the list's field mapping from `summary` to `description`, checked the returned data, and separated service errors from a valid empty list. I added focused tests and documented how the list connects to the rest of the application. Later priority filtering and additional test coverage were contributed under SCRUM-66 by another team member.

## Branch and submission status

The remote branch history was refreshed on October 4, 2026. All four tasks have task-named branches, authored commits, and merge evidence in the [case branch](https://bitbucket.org/cs3398-luna-f26/retedai/src/case/). The task commits are not yet included in the fetched `dev` or `main` branches.

The rubric's demo-branch requirement is met only if the team designates `case` as its demo branch. Otherwise, the team must promote the work through reviewed PRs before claiming that requirement is complete. This report does not verify live Jira Done status. Check each task's Jira status and exact title before submission. No new commits, pushes, or PRs were created while preparing this report.

My work includes frontend API integration, backend response changes, tests, documentation, and integration of teammates' persistence work. These links show the scope of my contribution; the report does not claim an equal workload based only on task or commit counts.

## Next steps for Sprint 2

The team's goal is to add or extend services for user management and AI help and refactor the code for better architecture. Basic auth and AI services already exist, so the next sprint will develop and integrate those foundations.

My planned next steps, subject to the team's task assignments, are:

1. **User management integration:** help connect user identity and engineer information to case creation, assignment, and editing. Replace reliance on demo identity headers with the team's verified authentication approach and test permission failures.
2. **AI help integration:** help connect case details to the AI service, display diagnosis results and knowledge sources, and handle loading and service errors. Keep provider credentials on the server and preserve human review before actions.
3. **Architecture refactoring:** help separate request handling, case business rules, and database operations. Consolidate duplicate update persistence paths while preserving timestamps and audit transactions.
4. **Tests and bug fixes:** add focused tests for the new service connections, review the proposed status/approval restrictions, and verify the case workflow through Kong as services are integrated.
5. **Documentation and delivery:** update API contracts and setup guidance, use Jira task branches, and help prepare the reviewed integration into the team's designated demo branch.

## Short implementation overview

My work connects the case screens to real backend data. The Create Case form sends a request through a shared helper, the case service validates and saves the record, and the returned ID opens the case details page. The Cases page loads stored cases on the server and passes them to the interactive list. My assignment changes return the saved engineer ID and assignment time, while my update document defines the rules and expected behavior for editing cases.

These contributions build on the team's UI design, FastAPI endpoints, PostgreSQL repository, and Kong routing. Browser requests use relative API paths, server-side requests use internal service addresses, and database operations remain in the backend. The work gives the team a connected case workflow to extend with user management and AI help.

## Detailed implementation and integration

### Creating a case

The Create Case page is an interactive React component. When the user submits valid case details, it calls `createCase()` from `web/lib/create-case.ts`. This exported function is available for the form to import and reuse. It sends `title`, `description`, and `priority` as JSON to `POST /api/cases`.

The helper checks the HTTP response, reads the returned JSON, and confirms that a nonempty case ID exists before reporting success. It handles failed requests, permission responses, validation errors, unreadable JSON, and missing IDs. The form disables submission while saving, preserves entered values after errors, and navigates to the saved case only after receiving its ID.

In Docker Compose, Kong forwards `/api/cases` requests to the FastAPI case service. When the frontend runs directly on its development port, the Next.js handler in `web/app/api/cases/route.ts` forwards the request instead. These are two routes to the same backend operation; the browser does not access PostgreSQL.

FastAPI validates the request and calls the case repository. The database-backed repository generates a UUID and stores the case and its creation action in one transaction. The service then calls the case-created event emitter, which currently logs an event envelope. My integration reused the team's existing persistence implementation and aligned the frontend fields with it.

### Loading and displaying cases

The home page, `web/app/page.tsx`, is a Next.js Server Component. It calls `serviceFetch("case", "/cases")`, which uses the internal case-service address and disables response caching. This happens on the web server; it is different from a browser calling `/api/cases` through Kong.

The existing case endpoint reads PostgreSQL through the repository. The page checks that the response is an array and that the fields consumed by the list have the expected types. A successful empty array displays an empty-state message. A failed request or invalid response displays an error and a retry link instead of suggesting that no cases exist.

Valid records are passed to `CaseList.tsx`. The existing client component handles search, status filtering, sorting, and links to case details. These controls operate on the records already loaded. My work connected that interface to the API and aligned `description` with the saved data. Later changes under SCRUM-66 added priority and assignee display and priority filtering.

### Returning stored assignment information

The assignment workflow uses the team's existing interface and endpoint to save an engineer assignment and an audit action. My SCRUM-28 change affects how the saved data is represented when cases are read afterward.

The repository queries include `assigned_to` and `assigned_at`, and the `Case` model exposes those fields in API responses. The repository still resolves `assigned_engineer` from the demo roster for compatibility. If the roster does not contain the saved ID, the stored ID and timestamp remain available even though the resolved engineer object is missing. Unassigned cases return null assignment fields.

This helps the case list, details page, and future user-management integration use persisted assignment data rather than depending entirely on a temporary roster lookup.

### Defining case updates

My SCRUM-17 document explains how an engineer should open a case, edit fields, submit a partial PATCH request, and see the saved values when reopening it. It documents required-field validation, allowed priorities, omitted-field behavior, error responses, timestamps, and atomic audit recording.

It also identifies proposed status-transition and approval rules. Those proposals must be distinguished from current behavior: documenting a permission restriction does not mean the backend enforces it. The document provides a handoff for the endpoint, repository, UI, and test owners and identifies duplicate persistence logic that should be consolidated without losing the audit action.

### Testing and remaining limits

The Create Case connection tests use mocked requests to check response and error handling. The case-list integration tests use mocked service data to check loading, field mapping, search, filtering, sorting, navigation, empty results, and malformed responses. Assertions compare actual behavior with the expected result and fail the test if they differ.

The existing SCRUM-58 integration document records 12 connection checks and six backend checks passing, a successful build, and a direct-port submission verified against an isolated PostgreSQL database. The SCRUM-63 document records six focused tests and a successful build, with no live database check in that round. These are historical results from those documents, not newly executed validation for this report. Mocked tests alone do not establish live service connectivity, and the earlier creation verification did not exercise the full Kong stack.

Verified user permissions, complete status-transition enforcement, and full-stack checks remain important integration work. My contributions provide the connections, response fields, tests, and documented contracts that the team can build on during the next sprint.
