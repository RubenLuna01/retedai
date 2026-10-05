# Sprint 1 UI Handoff

My work covers the browser interface for viewing, creating, editing, and assigning cases. These UI tasks are included in the `case` branch and live mainly in `web/`.

| Task | What was added |
| --- | --- |
| **SCRUM-62 — Case list** | Redesigned the main Cases page with searchable case rows, status filters, date sorting, selection checkboxes, and links to case details. Added case counts, status labels, and a message when no cases match. |
| **SCRUM-29 — Case assignment** | Added an assignment panel on the case details page. Users can see the current engineer, select an engineer, and assign or reassign the case. Includes loading, saving, success, and error messages. |
| **SCRUM-20 — Case update** | Added an expandable edit form for the title, description, priority, and status. Validates required text, saves changes through the API, and refreshes the case after a successful update. |
| **SCRUM-57 — Create Case design** | Redesigned the creation page with numbered form sections, required fields, a character counter, issue/impact choices, guidance, and a responsive layout. Added submission feedback and navigation to the created case. |

## Where the code lives

- `web/app/page.tsx` and `web/components/CaseList.tsx`: main case list.
- `web/components/CaseAssignment.tsx` and `CaseEditForm.tsx`: assignment and editing, shown on `web/app/cases/[id]/page.tsx`.
- `web/app/cases/new/page.tsx`: case creation page.
- `web/app/globals.css`: shared styling and responsive layouts.

## Integration notes

The screens use the case APIs to load and save data. SCRUM-58 later connected the SCRUM-57 design to the updated creation API: the text field uses `description`, impact choices became **Priority**, and **Issue type** is disabled until backend support exists. SCRUM-63 added case-list API integration and error handling; SCRUM-66 added priority filtering and priority/assignee display to the list.
