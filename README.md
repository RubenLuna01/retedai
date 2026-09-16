# ReTedAI

> ReTedAI is an AI-powered IT support platform that helps IT support engineers manage cases, investigate technical issues, recommend solutions, and safely execute approved troubleshooting actions, making IT support faster, more consistent, and more efficient.

## Table of Contents

* [Description](#description)
* [General Information](#general-information)
* [Technologies Used](#technologies-used)
* [Features](#features)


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

![ReTedAI Project Icon](./ReTedAI.jpg)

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
