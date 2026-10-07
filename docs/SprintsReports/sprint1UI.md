# Sprint 1 Contributions: Widyane Kasbi

## Summary

This document records my Sprint 1 UI contributions for the case workflow. My work covered four Jira tasks:

1. Case list design and interaction.
2. Case assignment interface.
3. Case update interface.
4. Create Case UI and user flow.

Each task has a Jira link, a matching task branch, Bitbucket commit links, merge evidence, and repository links to the content added.

## Task evidence

| Jira task | Task branch | Commits / merge evidence | Content added |
| --- | --- | --- | --- |
| [SCRUM-62 - Design the Case List Interface](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-62) | [SCRUM-62-task-1-design-the-case-list-int](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-62-task-1-design-the-case-list-int/) | [interactive list commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/3519266af9a278d7ff245e1615f185f0c47fcb44), [styling commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/47e0ddda899d79b417d3e883b9efd0f67ce2318b), [merge into UI branch](https://bitbucket.org/cs3398-luna-f26/retedai/commits/bd4a2bc0a7ae3051e6b19a7717f6a6368567d5bc) | [CaseList.tsx](https://bitbucket.org/cs3398-luna-f26/retedai/src/47e0ddda899d79b417d3e883b9efd0f67ce2318b/web/components/CaseList.tsx), [home page](https://bitbucket.org/cs3398-luna-f26/retedai/src/3519266af9a278d7ff245e1615f185f0c47fcb44/web/app/page.tsx) |
| [SCRUM-29 - Implement the React Case Assignment Interface](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-29) | [SCRUM-29-task---4-implement-the-react-case](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-29-task---4-implement-the-react-case/) | [assignment UI commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f8f4ea052adf81ea69345a176842750114fcd918), [merge into UI branch](https://bitbucket.org/cs3398-luna-f26/retedai/commits/e0983efd95865d8725c8931b69cf53184b1d90d2) | [CaseAssignment.tsx](https://bitbucket.org/cs3398-luna-f26/retedai/src/f8f4ea052adf81ea69345a176842750114fcd918/web/components/CaseAssignment.tsx), [case details page](https://bitbucket.org/cs3398-luna-f26/retedai/src/f8f4ea052adf81ea69345a176842750114fcd918/web/app/cases/%5Bid%5D/page.tsx) |
| [SCRUM-20 - Implement the React Case Update Interface](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-20) | [SCRUM-20-task---4-implement-the-react-case-update](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-20-task---4-implement-the-react-case-update/) | [update UI commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/66118f2960c7395ca6569cb45b29e3e09854415c), [merge into UI branch](https://bitbucket.org/cs3398-luna-f26/retedai/commits/69a1b860a0270d22c5205c33420891f36a6a7184) | [CaseEditForm.tsx](https://bitbucket.org/cs3398-luna-f26/retedai/src/66118f2960c7395ca6569cb45b29e3e09854415c/web/components/CaseEditForm.tsx), [case details page](https://bitbucket.org/cs3398-luna-f26/retedai/src/66118f2960c7395ca6569cb45b29e3e09854415c/web/app/cases/%5Bid%5D/page.tsx) |
| [SCRUM-57 - Design the Create Case UI and User Flow](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-57) | [SCRUM-57-task1-design-the-ui-and-user-flow](https://bitbucket.org/cs3398-luna-f26/retedai/src/SCRUM-57-task1-design-the-ui-and-user-flow/) | [form redesign commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f4f5d40eba548820bbb12879de3307724e80421f), [responsive styles commit](https://bitbucket.org/cs3398-luna-f26/retedai/commits/204c1fd68aa6d7118b2360e6a1f343a72aca88c8), [merge into UI branch](https://bitbucket.org/cs3398-luna-f26/retedai/commits/4b9a96d615c7fe324a5437729c43d2ab756fcc59) | [Create Case page](https://bitbucket.org/cs3398-luna-f26/retedai/src/f4f5d40eba548820bbb12879de3307724e80421f/web/app/cases/new/page.tsx), [shared styles](https://bitbucket.org/cs3398-luna-f26/retedai/src/204c1fd68aa6d7118b2360e6a1f343a72aca88c8/web/app/globals.css) |

## Contribution details

### SCRUM-62 - Case list interface

I added the interactive case list used on the main Cases page. The list includes searchable rows, status filtering, date sorting, selection checkboxes, case counts, status labels, case detail links, and an empty-results message.

### SCRUM-29 - Case assignment interface

I added the case assignment panel on the case details page. The UI shows the current engineer, lets the user choose an engineer, and supports assign or reassign actions with loading, success, and error states.

### SCRUM-20 - Case update interface

I added the case edit form for title, description, priority, and status. The form validates required text, submits updates through the case API route, and refreshes the case after a successful save.

### SCRUM-57 - Create Case UI and user flow

I redesigned the Create Case page with numbered sections, required fields, description guidance, priority choices, a character counter, responsive layout, and submission feedback.

## Current status

All four task branches follow the Jira task naming requirement and include Bitbucket commits. The work was merged into the `ui` branch and is present in the fetched `origin/case` and `origin/dev` branch history. If the team designates `case` or `dev` as the Sprint 1 demo branch, these tasks meet the merge requirement.
