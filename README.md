# ReTedAI

> ReTedAI is an AI-powered IT support platform that helps IT support engineers manage cases, investigate technical issues, recommend solutions, and safely execute approved troubleshooting actions, making IT support faster, more consistent, and more efficient.

## Table of Contents

* [Description](#description)
* [General Information](#general-information)
* [Technologies Used](#technologies-used)
* [Features](#features)
* [Sprint 1 Review and Demo](#sprint-1-review-and-demo)
  * [Burn-Up Chart](#burn-up-chart)
  * [Contributions](#contributions)
  * [Next Steps (Sprint 2)](#next-steps-sprint-2)


## Description

### Who We're Working With

ReTedAI is being developed by:

- Smith Chakradhar
- Widyane Kasbi
- Rubin Luna
- Diwas Pandit
- Dipesh Pandit

### What We're Creating
We are creating ReTedAI, an AI-powered IT support platform that helps engineers manage cases, analyze issues, find solutions, and perform approved troubleshooting actions.

### Who We're Creating It For
ReTedAI is for IT support engineers, help desk technicians, system administrators, and enterprise IT teams.

### Why We're Creating It
We are building ReTedAI to make IT support faster, more consistent, and more efficient by reducing repetitive investigation and troubleshooting work.

## General Information

![ReTedAI Project Icon](./image/ReTedAI.jpg)

ReTedAI is designed to improve the IT support workflow by combining traditional case management with AI-assisted investigation. The platform will provide support engineers with tools for managing cases, analyzing technical issues, searching relevant knowledge, recommending possible fixes, and safely performing approved troubleshooting actions.

A key goal of ReTedAI is to use AI as an assistant rather than replacing human decision-making. Support engineers remain responsible for reviewing recommendations and approving actions, especially when those actions may affect production systems.


## Technologies Used

### First Sprint Technologies

- [React.js](https://react.dev/) - frontend web application
- [FastAPI](https://fastapi.tiangolo.com/) - backend APIs and services
- [Python](https://www.python.org/) - backend development, AI integration, and automation
- [PostgreSQL](https://www.postgresql.org/) - application and support-case data storage
- [Docker](https://www.docker.com/) - containerizing and running application services
- [Git](https://git-scm.com/) - version control
- [Bitbucket](https://bitbucket.org/) - repository hosting and team collaboration
- [OpenAI API](https://openai.com/api/) - initial AI case-analysis prototype
- [Keycloak](https://www.keycloak.org/) - authentication and role-based access control

### Planned for Later Sprints

- [RabbitMQ](https://www.rabbitmq.com/) - asynchronous communication between services
- [Kubernetes](https://kubernetes.io/) - container orchestration
- [Minikube](https://minikube.sigs.k8s.io/) - local Kubernetes testing
- [pgvector](https://github.com/pgvector/pgvector) - vector similarity search
- Retrieval-Augmented Generation (RAG) - knowledge retrieval from documentation and previous support cases
- [Kong](https://konghq.com/) - API gateway, routing, authentication checks, rate limiting, and security
- [Prometheus](https://prometheus.io/) - system monitoring
- [Grafana](https://grafana.com/) - monitoring dashboards
- Loki or the EFK Stack - centralized logging
- Firebase Cloud Messaging (FCM) and an email provider - future notification services


## Features

The following are the initial features planned for Sprint 1:

### 1. Case Management

**What it does:**  
Allows IT support engineers to create, update, assign, and track IT support cases, including status, priority, comments, and case history.

**Who or what uses it:**  
Support engineers use this feature to manage and track support cases throughout their lifecycle.

**User Stories:**

- **Story 1:** As a support engineer, I would like to create a new IT support case so that I can record and begin tracking a customer's technical issue.
- **Story 2:** As a support engineer, I would like to view a list of support cases so that I can track the current state of issues assigned to me or the support team.
- **Story 3:** As a support engineer, I would like to update a support case so that I can keep the case information accurate as I investigate the issue.
- **Story 4:** As a support team member, I would like to assign a support case to an engineer so that responsibility for investigating the issue is clear.


### 2. AI Case Analysis

**What it does:**  
Analyzes a support case and suggests possible causes, troubleshooting steps, and a recommended response.

**Who or what uses it:**  
Support engineers use this feature to investigate technical issues more quickly.

**User Stories:**

- **Story 5:** As a support engineer, I would like to submit a support case for AI analysis so that I can receive possible causes and troubleshooting suggestions more quickly.
- **Story 6:** As a support engineer, I would like to review AI-generated recommendations before taking action so that I can make the final decision about how to troubleshoot a case.
- **Story 7:** As a support engineer, I would like AI analysis to be associated with a support case so that I can review previous analysis during the case lifecycle.


### 3. Knowledge Search

**What it does:**  
Searches documentation and previous support cases for relevant solutions and information.

**Who or what uses it:**  
The ReTedAI AI service and support engineers use this feature to find information that may help resolve a support case.

**User Stories:**

- **Story 8:** As a support engineer, I would like to search technical documentation and previous support cases so that I can find information that may help resolve an issue.
- **Story 9:** As a support engineer, I would like to view the details of a knowledge search result so that I can understand how it may apply to the current support case.


### 4. Authentication and Access Control

**What it does:**

Provides secure login and access to support tools based on assigned permissions.

**Who or what uses it:**

Support engineers use this feature to securely access ReTedAI.

**User Stories:**

- **Story 10:** As a support engineer, I would like to securely log into ReTedAI so that I can access the support tools according to my assigned permissions.


## Sprint 1 Review and Demo

**Sprint duration:** September 21 – October 2, 2026 &nbsp;·&nbsp; **Demo branch:** `dev`

Sprint 1 delivered the Case Management foundation of ReTedAI: creating, listing, updating, and assigning support cases, with automated tests across the stack and CI running on Bitbucket Pipelines. Every task was worked on a branch named after its Jira task, reviewed through a Bitbucket pull request, merged into the `case` area branch, and promoted to the demo branch `dev` through [pull request #26 — SPRINT 1 (Merge) - Team Luna](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/26). All 22 Sprint 1 tasks are marked **Done** in Jira.

### Burn-Up Chart

![Sprint 1 Burn-Up Chart](./image/Sprint_1.png)

The burn-up chart (SCRUM Sprint 1, 57 story points of scope) shows completed work rising in steady increments from September 23 through October 2 rather than in a single late spike, with commits spread across the sprint and tracking close to the ideal burn rate.

### Contributions

Each task below links to its Jira issue and to the Bitbucket pull request where it was reviewed and merged. A few tasks were merged through stacked task branches without a standalone pull request; those link directly to their commit on the demo branch.

#### Smith Chakradhar

> Database and PostgreSQL persistence for the case service, plus the case-assignment data design.

- **SCRUM-26 — Task 1: Design the Case Assignment Workflow and Data Requirements**  
  Jira: [SCRUM-26](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-26) &nbsp;·&nbsp; Pull Request: [#16](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/16)
- **SCRUM-19 — Task 3: Implement PostgreSQL Persistence for Case Updates**  
  Jira: [SCRUM-19](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-19) &nbsp;·&nbsp; Pull Request: [#15](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/15)
- **SCRUM-60 — Task 4: Create the PostgreSQL Database Structure for Support Cases**  
  Jira: [SCRUM-60](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-60) &nbsp;·&nbsp; Pull Request: [#2](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/2)
- **SCRUM-65 — Task 4: Implement PostgreSQL Queries to Retrieve and Filter Cases**  
  Jira: [SCRUM-65](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-65) &nbsp;·&nbsp; Pull Request: [#14](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/14)

#### Widyane Kasbi

> React frontend — UI design and interfaces for creating, listing, updating, and assigning cases.

- **SCRUM-57 — Task 1: Design the Create-Case UI and User Flow (React.js)**  
  Jira: [SCRUM-57](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-57) &nbsp;·&nbsp; Pull Request: [#1](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/1)
- **SCRUM-62 — Task 1: Design the Case-List Interface and Interaction Flow**  
  Jira: [SCRUM-62](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-62) &nbsp;·&nbsp; Pull Request: [#19](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/19)
- **SCRUM-20 — Task 4: Implement the React Case Update Interface**  
  Jira: [SCRUM-20](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-20) &nbsp;·&nbsp; Pull Request: [#20](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/20)
- **SCRUM-29 — Task 4: Implement the React Case Assignment Interface**  
  Jira: [SCRUM-29](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-29) &nbsp;·&nbsp; Pull Request: [#18](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/18)

#### Ruben Luna Tienda

> Case workflow design and the frontend–backend integration for case creation, listing, and assignment storage.

- **SCRUM-17 — Task 1: Re-evaluate the Case Update Workflow and Validation Rules**  
  Jira: [SCRUM-17](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-17) &nbsp;·&nbsp; Pull Request: [#21](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/21)
- **SCRUM-58 — Task 2: Implement the Create Case Form and Connect it to the Backend API**  
  Jira: [SCRUM-58](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-58) &nbsp;·&nbsp; Pull Request: [#4](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/4)
- **SCRUM-63 — Task 2: Implement the Case List and Connect it to the Case-List API**  
  Jira: [SCRUM-63](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-63) &nbsp;·&nbsp; Pull Request: [#17](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/17)
- **SCRUM-28 — Task 3: Implement PostgreSQL Storage for Case Assignment**  
  Jira: [SCRUM-28](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-28) &nbsp;·&nbsp; Pull Request: [#22](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/22)

#### Diwas Pandit

> Automated testing across the React frontend and FastAPI/PostgreSQL backend, plus migrating CI to Bitbucket Pipelines.

- **SCRUM-21 — Task 5: Create Unit Tests for the Case Update Feature**  
  Jira: [SCRUM-21](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-21) &nbsp;·&nbsp; Pull Request: [#23](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/23)
- **SCRUM-30 — Task 5: Create Unit Tests for the Case Assignment Feature**  
  Jira: [SCRUM-30](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-30) &nbsp;·&nbsp; Pull Request: [#24](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/24)
- **SCRUM-61 — Task 5: Create Automated Unit Tests for the Create Case Feature**  
  Jira: [SCRUM-61](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-61) &nbsp;·&nbsp; Pull Request: [#6](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/6)
- **SCRUM-66 — Task 5: Automated Tests for Case Retrieval, Filtering, Permissions, and Case-List UI**  
  Jira: [SCRUM-66](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-66) &nbsp;·&nbsp; Commit: [`57598ad`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/57598ad)
- **SCRUM-67 — Task 6: Add Frontend Unit Tests for the Create Case Form**  
  Jira: [SCRUM-67](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-67) &nbsp;·&nbsp; Pull Request: [#5](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/5)
- **SCRUM-68 — Migrate CI from GitHub Actions to Bitbucket Pipelines**  
  Jira: [SCRUM-68](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-68) &nbsp;·&nbsp; Pull Request: [#25](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/25)

#### Dipesh Pandit

> FastAPI backend endpoints for case update, assignment, creation, and retrieval.

- **SCRUM-18 — Task 2: Implement the FastAPI Case Update Endpoint**  
  Jira: [SCRUM-18](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-18) &nbsp;·&nbsp; Commit: [`c235727`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/c235727)
- **SCRUM-27 — Task 2: Implement the FastAPI Case Assignment Endpoint**  
  Jira: [SCRUM-27](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-27) &nbsp;·&nbsp; Pull Request: [#7](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/7)
- **SCRUM-59 — Task 3: Implement the FastAPI Create-Case Endpoint**  
  Jira: [SCRUM-59](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-59) &nbsp;·&nbsp; Commit: [`a20be5a`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/a20be5a)
- **SCRUM-64 — Task 3: Implement the FastAPI Case-Retrieval Endpoint with Filtering**  
  Jira: [SCRUM-64](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-64) &nbsp;·&nbsp; Pull Request: [#3](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/3)

### Next Steps (Sprint 2)

Building on the Case Management foundation, Sprint 2 moves into AI case analysis, knowledge search, and authentication, and begins replacing the in-memory development repositories with real persistence.

- **Smith Chakradhar:** Replace the in-memory case repository with PostgreSQL persistence behind the existing interfaces, and stand up the knowledge-service schema with pgvector for embeddings.
- **Widyane Kasbi:** Build the React UI for AI case analysis (submitting a case and reviewing recommendations) and for knowledge search, and design the authentication/login flow.
- **Ruben Luna Tienda:** Implement case comments and the action approval workflow, and wire the case views to the knowledge-search results.
- **Diwas Pandit:** Extend automated test coverage to the AI and knowledge services, and add end-to-end smoke tests through the Kong gateway.
- **Dipesh Pandit:** Build the FastAPI endpoints for the AI service (retrieval orchestration and provider calls) and the knowledge service (document ingestion and hybrid search).

## Sprint 2 Review and Demo

**Sprint duration:** October 14–30, 2026 &nbsp;·&nbsp; **Sprint 2 integration branch:** [`ai`](https://bitbucket.org/cs3398-luna-f26/retedai/branch/ai)

Sprint 2 added Keycloak authentication, AI case analysis with saved results, and ranked knowledge search. Jira marks all 20 product tasks **Done**, with four assigned to each team member. The integrated commits below are on `ai`. Promotion to `dev`, the Sprint 1 demo branch, is a Sprint 3 follow-up.

### Burn-Up Chart

![Sprint 2 Burn-Up Chart](./image/Sprint_2.png)

Completed work rose throughout the sprint and reached the 58-point scope on October 30.

### Contributions

Each entry links to the Jira task, its Bitbucket branch and pull request, and the commit that brought the work into `ai`.

#### Smith Chakradhar

> Integration and unit tests for authentication, AI analysis, saved analyses, and knowledge search.

- **SCRUM-31 — Task -5 Unit Test Association, Retrieval, Timestamping, and Isolation**<br>
  [Jira SCRUM-31](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-31) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-31-task--5-unit-test-association-r) &nbsp;·&nbsp; [Commit `15b5b03`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/15b5b031bc84bb4353b224915259a3acff3743b7) &nbsp;·&nbsp; [Pull request #46](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/46)
- **SCRUM-36 — Task -5 Unit Test the Search Endpoint**<br>
  [Jira SCRUM-36](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-36) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-36-task--5-unit-test-the-search-en) &nbsp;·&nbsp; [Commit `d93467a`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/d93467af8010514ee71db00ee4fcc84065301fef) &nbsp;·&nbsp; [Pull request #47](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/47)
- **SCRUM-41 — Task 5: Create Unit Tests for AI Case Analysis**<br>
  [Jira SCRUM-41](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-41) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-41-task-5-create-unit-tests-for-ai) &nbsp;·&nbsp; [Commit `1c2dc79`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/1c2dc79e9cb8d410f3807c0071ed927b911c188a) &nbsp;·&nbsp; [Pull request #42](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/42)
- **SCRUM-56 — Task 5: Unit & Integration Testing for Authentication**<br>
  [Jira SCRUM-56](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-56) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-56-task-5-unit-integration-testing) &nbsp;·&nbsp; [Commit `179eb27`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/179eb276236c221b0a7757acab8178d5888987e2) &nbsp;·&nbsp; [Pull request #34](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/34)

#### Widyane Kasbi

> Keycloak sign-in and protected routes, knowledge search UI, and AI analysis on case details.

- **SCRUM-32 — Task -1 Design Search UI and API Contract**<br>
  [Jira SCRUM-32](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-32) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-32-task--1-design-search-ui-and-ap) &nbsp;·&nbsp; [Commit `858397c`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/858397cfab597268a9d0a03bf5dd3f2002bd516d) &nbsp;·&nbsp; [Pull request #35](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/35)
- **SCRUM-35 — Task -4 Build Search Bar and Results List, Including Empty State**<br>
  [Jira SCRUM-35](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-35) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-35-task--4-build-search-bar-and-re) &nbsp;·&nbsp; [Commit `09d6ac4`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/09d6ac41ecfa21957daa9314367acf88cc0ae0ec) &nbsp;·&nbsp; [Pull request #45](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/45)
- **SCRUM-39 — Task 3: Implement AI Analysis on the Case Details Page**<br>
  [Jira SCRUM-39](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-39) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-39-task-3-implement-ai-analysis-on) &nbsp;·&nbsp; [Commit `475840a`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/475840af7d1fd1490ff8f9d8f1cc49e8df842554) &nbsp;·&nbsp; [Pull request #41](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/41)
- **SCRUM-55 — Task 4: Frontend Authentication Implementation (React)**<br>
  [Jira SCRUM-55](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-55) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-55-task-4-frontend-authentication-) &nbsp;·&nbsp; [Commit `f5e9fa0`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f5e9fa0913d604d6a5a63df74522a61883872f32) &nbsp;·&nbsp; [Pull request #33](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/33)

#### Ruben Luna Tienda

> AI analysis flow and failure handling, saved-analysis timestamps on case details, and Keycloak integration design.

- **SCRUM-25 — Task -4 Display Stored Analysis with Timestamp on Case Detail View**<br>
  [Jira SCRUM-25](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-25) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-25-task--4-display-stored-analysis-timestamp-case-detail-view) &nbsp;·&nbsp; [Commit `345fac9`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/345fac9b2b154678f7ebbb4bc64b90059b3625df) &nbsp;·&nbsp; [Pull request #44](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/44)
- **SCRUM-37 — Task 1: Design the AI Case Analysis Flow**<br>
  [Jira SCRUM-37](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-37) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-37-task-1-design-ai-case-analysis-flow) &nbsp;·&nbsp; [Commit `2cdb038`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/2cdb03841adbc4fcaa6f59e877830af73a39f0fe) &nbsp;·&nbsp; [Pull request #31](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/31)
- **SCRUM-40 — Task 4: Implement AI Analysis Failure and Error Handling(No AI)**<br>
  [Jira SCRUM-40](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-40) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-40-task-4-implement-ai-failure-and-error-handling) &nbsp;·&nbsp; [Commit `a846518`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/a84651842718a28029229ed277d205da9c52d4a1) &nbsp;·&nbsp; [Pull request #39](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/39)
- **SCRUM-52 — Task 1: Authentication Flow Design (Keycloak Integration)**<br>
  [Jira SCRUM-52](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-52) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-52-task-1-authentication-flow-design) &nbsp;·&nbsp; [Commit `a1f6420`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/a1f6420c78580e67103046c9259aa8591497e404) &nbsp;·&nbsp; [Pull request #32](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/32)

#### Diwas Pandit

> AI analysis endpoints and retrieval, knowledge search ranking, and backend authentication middleware.

- **SCRUM-24 — Task -3 Implement Retrieval Endpoint Scoped to One Case**<br>
  [Jira SCRUM-24](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-24) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-24-task--3-implement-retrieval-end) &nbsp;·&nbsp; [Commit `0351b67`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/0351b67ef52070b33d897bc8bd2a5ac299372959) &nbsp;·&nbsp; [Pull request #40](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/40)
- **SCRUM-34 — Task -3 Implement Relevance Ranking and Keyword-Highlighted Snippets**<br>
  [Jira SCRUM-34](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-34) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-34-task--3-implement-relevance-ran) &nbsp;·&nbsp; [Commit `c03f029`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/c03f029f9cea2a798ddf8ef2fe0d6c9097e0b121) &nbsp;·&nbsp; [Pull request #43](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/43)
- **SCRUM-38 — Task 2: Implement the Backend AI Analysis Endpoint**<br>
  [Jira SCRUM-38](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-38) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-38-task-2-implement-the-backend-ai) &nbsp;·&nbsp; [Commit `4555082`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/4555082309b5531f9f8fc90ff3a907e2b3ea7dda) &nbsp;·&nbsp; [Pull request #29](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/29)
- **SCRUM-53 — Task 2: Backend Authentication Middleware & Protected APIs**<br>
  [Jira SCRUM-53](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-53) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-53-task-2-backend-authentication-m) &nbsp;·&nbsp; [Commit `5ea084f`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/5ea084f50862c30d13914f1d99f75785eb6c6c59) &nbsp;·&nbsp; [Pull request #30](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/30)

#### Dipesh Pandit

> PostgreSQL schemas for saved analyses and knowledge search, plus Keycloak configuration and user setup.

- **SCRUM-22 — Task -1 Design AI Analysis Schema Linked to Case**<br>
  [Jira SCRUM-22](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-22) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-22-task--1-design-ai-analysis-sche) &nbsp;·&nbsp; [Commit `150046c`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/150046c9289d289a1072b09229df7c8efcb6e939) &nbsp;·&nbsp; [Pull request #27](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/27) (declined)
- **SCRUM-23 — Task -2 Persist Analysis on Save with Case Link and Timestamp**<br>
  [Jira SCRUM-23](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-23) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-23-task--2-persist-analysis-on-sav) &nbsp;·&nbsp; [Commit `d0f2a49`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/d0f2a4918e1ca918c7ab38337a69b24cc935e7f2) &nbsp;·&nbsp; [Pull request #38](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/38)
- **SCRUM-33 — Task -2 Implement Full-Text Search Endpoint in PostgreSQL**<br>
  [Jira SCRUM-33](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-33) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-33-task--2-implement-full-text-sea) &nbsp;·&nbsp; [Commit `f918e42`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f918e42966c38c8cf951c75079e138bc1105b527) &nbsp;·&nbsp; [Pull request #37](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/37)
- **SCRUM-54 — Task 3: Keycloak Configuration & User Setup**<br>
  [Jira SCRUM-54](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-54) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-54-task-3-keycloak-configuration-u) &nbsp;·&nbsp; [Commit `29b298e`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/29b298e3ebd4bcdfb521d099c29978aa235add47) &nbsp;·&nbsp; [Pull request #28](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/28)

### Exceptions and Follow-up

- **SCRUM-22** reached `ai` through the squash commit linked above. Bitbucket records its pull request as declined.
- Jira also marks three unassigned course setup tasks **Done** in Sprint 2. These cover team work setup and Jira tooling. No corresponding product branches, commits, or pull requests were identified. [SCRUM-1 — Start here: Add your team's wor](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-1) · [SCRUM-2 — Connect your coding agent to Jira](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-2) · [SCRUM-3 — Connect Atlassian Rovo MCP to your local coding tools](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-3)
- The authentication follow-ups below are outside the Sprint 2 Jira filter. Both changes reached `ai`, and their Jira statuses still differ from Bitbucket's merge status. PR #49 uses SCRUM-72 in its title and commit message, while its source branch uses SCRUM-75.

- **SCRUM-72 — Restore the Keycloak login, route guard, and token forwarding in the web app**<br>
  [Jira SCRUM-72](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-72) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-72-restore-the-keycloak-login-route-guard-token-forwarding-webApp) &nbsp;·&nbsp; [Commit `4c4c0b1`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/4c4c0b12355109ee2572c15466791b446f467c16) &nbsp;·&nbsp; [Pull request #48](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/48)
  Jira status **In Progress**. Ruben Luna Tienda restored the frontend authentication flow.
- **SCRUM-75 — Fix: Auth issue with login**<br>
  [Jira SCRUM-75](https://cs3398-luna-f26.atlassian.net/browse/SCRUM-75) &nbsp;·&nbsp; [Branch](https://bitbucket.org/cs3398-luna-f26/retedai/branch/SCRUM-75-fix-auth-issue-with-login) &nbsp;·&nbsp; [Commit `f5b99ae`](https://bitbucket.org/cs3398-luna-f26/retedai/commits/f5b99ae1a6dcb4437a822806bd85f6c227a85cf3) &nbsp;·&nbsp; [Pull request #49](https://bitbucket.org/cs3398-luna-f26/retedai/pull-requests/49)
  Jira status **To Do** and unassigned. Smith Chakradhar corrected the layout and token header format.

### Next Steps (Sprint 3)

- **Smith Chakradhar** will expand regression coverage for authorization, AI provider failures, and knowledge-search fallbacks, and add end-to-end checks through Kong.
- **Widyane Kasbi** will consolidate frontend session and API helpers and reuse result cards, loading states, and empty states across AI and search views.
- **Ruben Luna Tienda** will verify sign-in, protected routes, and saved-analysis timestamps through the demo gateway, and document schema updates for existing local database volumes.
- **Diwas Pandit** will add semantic search with production embeddings, cache repeated lookups with Redis, and connect case events to RabbitMQ and the automation service.
- **Dipesh Pandit** will add versioned database migrations, improve retrieval traceability, design an automation whitelist and audit trail, and help promote `ai` to `dev`.
