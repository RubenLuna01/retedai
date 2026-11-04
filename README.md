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
