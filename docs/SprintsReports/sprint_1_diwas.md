# Sprint 1 Report — Diwas Pandit

**Repository:** [cs3398-luna-f26/retedai](https://bitbucket.org/cs3398-luna-f26/retedai/src/main/)
**Demo branch:** `case` (all integrated Sprint 1 case + web work lives here)
**Git identities:** `diwaspandit <zxh15@txstate.edu>` (lab machines) and `diwaspandit <panditdiwas12@gmail.com>` (laptop)


## My role this sprint

If I had to describe what I owned in Sprint 1 in one line: I was the person who made sure the case workflow actually worked, and kept working. Most of my commits aren't features you can click on. They're the test suites behind them, the CI that runs those tests, the assignment route I hardened, and the merges that pulled everyone's branches together into `case`.

My work fell into four areas — testing the backend, testing the frontend, the case assignment feature, and moving CI onto Bitbucket Pipelines — plus a steady amount of reviewing and integration work as the owner of the `case` branch.

## Jira tasks completed

Each task has its own branch, one or more commits, and was merged into the `case` demo branch.

| Jira Task | Title | Bitbucket (PR / commits) |
| --- | --- | --- |
| [SCRUM-61](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-61) | Task 5 — Create automated unit tests for the create-case feature | [PR #6](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/6) · [80f3acc](https://bitbucket.org/cs3398-luna-f26/retedai/commits/80f3acc) · [976c65a](https://bitbucket.org/cs3398-luna-f26/retedai/commits/976c65a) · [c736a1c](https://bitbucket.org/cs3398-luna-f26/retedai/commits/c736a1c) |
| [SCRUM-67](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-67) | Task 6 — Add frontend unit tests for the Create Case form | [PR #5](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/5) · [1b17518](https://bitbucket.org/cs3398-luna-f26/retedai/commits/1b17518) · [fe95adf](https://bitbucket.org/cs3398-luna-f26/retedai/commits/fe95adf) · [ffde44e](https://bitbucket.org/cs3398-luna-f26/retedai/commits/ffde44e) |
| [SCRUM-21](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-21) | Task 5 — Create unit tests for the case update feature | [PR #23](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/23) · [85ff51a](https://bitbucket.org/cs3398-luna-f26/retedai/commits/85ff51a) · [7382478](https://bitbucket.org/cs3398-luna-f26/retedai/commits/7382478) · [4ef0668](https://bitbucket.org/cs3398-luna-f26/retedai/commits/4ef0668) |
| [SCRUM-30](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-30) | Task 5 — Create unit tests for the case assignment feature (+ route hardening) | [PR #24](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/24) · [8641ad6](https://bitbucket.org/cs3398-luna-f26/retedai/commits/8641ad6) · [de7effb](https://bitbucket.org/cs3398-luna-f26/retedai/commits/de7effb) · [c347b45](https://bitbucket.org/cs3398-luna-f26/retedai/commits/c347b45) · [fc773f2](https://bitbucket.org/cs3398-luna-f26/retedai/commits/fc773f2) |
| [SCRUM-66](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-66) | Task 5 — Automated tests for case retrieval, filtering, permissions, and the case list | [3c0b2c8](https://bitbucket.org/cs3398-luna-f26/retedai/commits/3c0b2c8) · [5dfdc11](https://bitbucket.org/cs3398-luna-f26/retedai/commits/5dfdc11) · [57598ad](https://bitbucket.org/cs3398-luna-f26/retedai/commits/57598ad) · merged in [0480f19](https://bitbucket.org/cs3398-luna-f26/retedai/commits/0480f19) |
| [SCRUM-68](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-68) | Migrate CI from GitHub Actions to Bitbucket Pipelines | [PR #25](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/25) · [aa45704](https://bitbucket.org/cs3398-luna-f26/retedai/commits/aa45704) · [babe0ce](https://bitbucket.org/cs3398-luna-f26/retedai/commits/babe0ce) · [30b3056](https://bitbucket.org/cs3398-luna-f26/retedai/commits/30b3056) |

I also reviewed and merged a stack of the team's PRs into `case` — PR #1 (UI design), PR #2 (Postgres data), PR #4 (create-case form), PR #5, PR #6, PR #23, PR #24, PR #25 — and integrated the `ui`, assignment-storage, and case-list branches.

## Testing the case service (SCRUM-61, SCRUM-21, SCRUM-66)

This is where I spent most of my time, and it's the part I'm most comfortable claiming.

For **SCRUM-61** I built the first real test coverage for the create-case endpoint. The tricky part wasn't writing the assertions, it was making the tests isolated — each one needed its own clean fixture so one test's data couldn't leak into the next — and registering an integration pytest marker so the slow, dependency-heavy tests stayed separate from the fast unit ones. I also documented how to actually run them, because a test suite nobody knows how to run is the same as no test suite.

**SCRUM-21** extended that to the update endpoint. I covered the service-level behavior and then added PostgreSQL persistence tests, which mattered because the in-memory repo and the real database can quietly disagree about things like `updated_at` and partial updates. Catching that in a test is a lot cheaper than catching it in a demo.

**SCRUM-66** was the biggest single ticket I touched — around twelve commits by the end. The goal was coverage for case retrieval, filtering, and permissions. A lot of those commits are me re-aligning tests with the current contract as the API kept moving under me, swapping an in-memory repository into the shared fixtures, and getting the Postgres filter tests to agree with the service. It was iterative and occasionally frustrating, but by the end the case service had real coverage on the paths that matter.

## Testing the frontend (SCRUM-67, plus the web side of SCRUM-21 / SCRUM-66)

The Python side already had pytest, but the Next.js app had nothing. For **SCRUM-67** I stood up the whole frontend testing stack from zero: Vitest, Testing Library, jsdom, a setup file, and the config. Getting the `@` path alias to resolve inside Vitest took a couple of tries, which is why that fix shows up more than once in the log.

Once the harness existed, I used it: tests for the Create Case form, the case edit form (SCRUM-21), and the case assignment panel (SCRUM-30). The point wasn't to chase a coverage number — it was to pin down the behavior our teammates' UI depended on so a later change couldn't silently break it.

## Case assignment feature (SCRUM-30)

This one went beyond tests. The assign route needed to validate that the person being assigned is a real engineer, not just any string, so I added that validation on the single assign route. I also removed a duplicate assignment request and a duplicate repository method that had crept in while branches were built in parallel, and dropped a redundant assignment proxy route. Then I covered all of it — unit behavior, the assign-route API tests, the web panel, and PostgreSQL assignment storage — and documented the assign route contract so the team had one source of truth for it.

## Case list display (SCRUM-66, web)

Alongside the tests I did one visible frontend piece: showing priority and assignee on the case summary and letting the list be filtered by priority. The UI team designed the list; this wired the newer backend fields through to what the user sees and made the priority filter real rather than cosmetic.

## Moving CI onto Bitbucket (SCRUM-68)

Our repo is on Bitbucket, but we'd started with a GitHub Actions workflow that was never going to run. For SCRUM-68 I added the Bitbucket Pipelines configuration, removed the dead GitHub Actions file so nobody got confused by it, and corrected the branch and CI policy in the repo docs to match how we actually work (task branches → area branches → `dev` → `main`). The configuration is committed and ready, but the pipeline hasn't actually executed yet: enabling Pipelines on the repository needs workspace-admin approval, which is still pending. So the config exists and the tests run locally, but automated CI runs are blocked on that approval.

## Challenges and what I'd do differently

The recurring theme of my sprint was the API contract moving while I was testing against it — several SCRUM-66 commits are literally "align tests with the current contract." It worked, but it taught me that tests and the endpoint want to be written closer together, ideally test-first, so the contract is nailed down before three people build on top of it.

The other lesson was fixtures. Early on my tests shared too much state and I had to go back and isolate them. Starting with an in-memory repository in the shared fixtures from day one would have saved a round of rework.

## Where things stand

By sprint end the case service and the web app both had working test suites, the Bitbucket Pipelines configuration was committed (CI execution still pending admin approval to enable Pipelines on the repo), and the assignment route was validated and documented. When the full Docker Compose stack was run on `case`, all nine containers came up healthy and the case-service suite passed.

## Next steps (Sprint 2)

- **Promote `case` → `dev` → `main`.** Right now `main` and `dev` still sit at the starter commit; the integrated Sprint 1 work needs to flow up through a reviewed release PR so the demo branch and `main` agree.
- **Move to test-first for new endpoints**, so the contract is fixed before the frontend and other services build on it.
- **Get Pipelines enabled** (workspace-admin approval) so the committed CI config actually runs on each PR, then add coverage reporting so test coverage is visible per PR instead of being checked by hand.
- **Expand integration tests** across service boundaries (case → automation/knowledge through Kong) now that the unit layer is solid.
- **Re-enable the 7 case-service tests** currently skipped while waiting on SCRUM-60 once that storage work lands.
