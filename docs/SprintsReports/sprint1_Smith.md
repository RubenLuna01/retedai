# Sprint 1 Contributions – Smith Chakradhar

**Repository:** [cs3398-luna-f26/retedai](https://bitbucket.org/cs3398-luna-f26/retedai/src/main/)
**Demo branch:** `case` (all integrated Sprint 1 case and backend work lives here)
**Git identities:** `Smith <ulx21@txstate.edu>`, and `smithafk~ <smithckd13@gmail.com>`

## Summary

I focused on the case backend and database work for Sprint 1. My tasks added PostgreSQL persistence for case creation, filtering, update behavior, and the assignment design so the app could save and read real case data in the shared team branch.

My completed Jira tasks for Sprint 1 are:

- SCRUM-60
- SCRUM-65
- SCRUM-26
- SCRUM-19

### SCRUM-60 – Task 4 — Create the PostgreSQL data access layer for case creation

- **Jira:** [SCRUM-60](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-60)
- **Branch:** `SCRUM-60-task-4-create-the-postgresql-da`
- **Commits / Pull Request:** [PR #2](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/2), [8b0b3fe](https://bitbucket.org/cs3398-luna-f26/retedai/commits/8b0b3fe), [b100412](https://bitbucket.org/cs3398-luna-f26/retedai/commits/b100412)
- **What I changed:** This work implemented PostgreSQL persistence for case management. The repository and database schema stored and loaded case data such as `title`, `description`, `priority`, and `status`, and it wrote action records such as `case.created` so new cases could be saved and tracked.
- **Integration:** This connected the FastAPI backend to the React create-case flow and the PostgreSQL database so a case could be created and then read back by the app.
- **Status:** merged into the team's demo branch (`case`)

### SCRUM-65 – Task 4 — Implement the PostgreSQL case list filter

- **Jira:** [SCRUM-65](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-65)
- **Branch:** `SCRUM-65-task-4-implement-the-postgresql`
- **Commits / Pull Request:** [PR #14](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/14), [93e22d2](https://bitbucket.org/cs3398-luna-f26/retedai/commits/93e22d2), [60f82f3](https://bitbucket.org/cs3398-luna-f26/retedai/commits/60f82f3)
- **What I changed:** I updated the repository list query so it could filter cases by `status` and `priority` in PostgreSQL instead of returning all cases.
- **Integration:** This helped the case list match the API contract the frontend used and let teammates show filtered results reliably.
- **Status:** merged into the team's demo branch (`case`)

### SCRUM-26 – Task 1 — Design the case assignment workflow

- **Jira:** [SCRUM-26](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-26)
- **Branch:** `SCRUM-26-task---1-design-the-case-assign`
- **Commits / Pull Request:** [PR #16](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/16), [05b9b5b](https://bitbucket.org/cs3398-luna-f26/retedai/commits/05b9b5b), [79dc143](https://bitbucket.org/cs3398-luna-f26/retedai/commits/79dc143)
- **What I changed:** I added the design document for the assignment flow, including how the case should store assignee data, assignment timestamps, and the API contract for assignment behavior.
- **Integration:** This gave the team a shared plan so the frontend, backend, and database could all use the same assignment rules.
- **Status:** merged into the team's demo branch (`case`)

### SCRUM-19 – Task 3 — Implement PostgreSQL persistence for case update functionality

- **Jira:** [SCRUM-19](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-19)
- **Branch:** `SCRUM-19-task---3-implement-postgresql-p`
- **Commits / Pull Request:** [PR #15](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/15), [d6a5207](https://bitbucket.org/cs3398-luna-f26/retedai/commits/d6a5207), [015d27b](https://bitbucket.org/cs3398-luna-f26/retedai/commits/015d27b)
- **What I changed:** I added the repository update method that saved allowed case field changes in PostgreSQL and updated the timestamp when the case was edited.
- **Integration:** This let the case update API store real database-backed changes while the rest of the case workflow kept using the same data model.
- **Status:** merged into the team's demo branch (`case`)

### Integration Summary

This work connects the React frontend, FastAPI backend, and PostgreSQL database by letting case pages and APIs read and write the same stored case data. The completed work was merged into the single team demo branch (`case`), so it can run with teammates' features and be demoed together. It gave the project a working case-management base for later sprint work.

### Next Steps – Sprint 2

- improve the PostgreSQL case schema and add more case fields or actions
- add and fix tests for the database and backend case update/list work
- fix integration bugs and support more case-management features such as status transitions or assignment validation
