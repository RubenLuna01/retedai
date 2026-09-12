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

<!-- Add the ReTedAI project image/icon below. -->
<!-- Replace the example path with the actual location and filename of your image. -->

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


### 2. AI Case Analysis

**What it does:**  
Analyzes a support case and suggests possible causes, troubleshooting steps, and a recommended response.

**Who or what uses it:**  
Support engineers use this feature to investigate technical issues more quickly.


### 3. Knowledge Search

**What it does:**  
Searches documentation and previous support cases for relevant solutions and information.

**Who or what uses it:**  
The ReTedAI AI service and support engineers use this feature to find information that may help resolve a support case.