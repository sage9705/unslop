# 10 - Application Architecture

*`00-foundations/10-application-architecture/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

In `09-api-development`, you built an API with several resources and operations. Initially, putting everything in one Python file was reasonable.

But imagine the application now handles:
- users
- projects
- tasks
- comments
- validation
- database queries
- error responses

A single file gradually turns into:

```
app.py
│
├── HTTP request handling
├── Route definitions
├── User creation logic
├── Task management logic
├── SQL queries
├── Input validation
├── Error handling
└── Response formatting
```

The problem isn't the number of lines. It's that unrelated responsibilities are mixed together. Changing how a task is validated means scrolling past SQL queries and HTTP header code.

The central question of this section is:

> **How should we organize a growing application so that each part has a clear responsibility and the whole system remains understandable?**

---

## The Central Mental Model

A growing application has different responsibilities:

```
Routes and Handlers
  Receive requests and prepare responses
        |
        v
Application Logic
  Coordinate operations and implement business rules
        |
        v
Data Access
  Retrieve and store information
        |
        v
Database
  Persist application information
```

These are **responsibilities**, not mandatory folder names. You should understand *why* they are separated before deciding how to organize files and folders.

Notice the distinction from the previous module:
- **API design** concerns what the application exposes to its clients.
- **Application architecture** concerns how the application is organized internally to provide that functionality.

---

## Prerequisites

Before starting, you should have completed:
- `01-programming` (functions, modules)
- `03-files-and-data` (structured data)
- `05-databases` (SQL, relational modeling)
- `06-first-server` (HTTP handlers)
- `08-http-deep-dive` (HTTP messages and semantics)
- `09-api-development` (resource-oriented APIs)

---

## What You'll Understand

- Why applications need structure as they grow.
- How to identify distinct responsibilities and draw boundaries.
- Why separation of concerns matters.
- How Python modules and packages organize code.
- What belongs in a route handler vs. business logic vs. data access.
- What cohesion and coupling mean in practice.
- How dependency direction affects maintainability.
- How to refactor existing code without changing its behavior.

---

## Learning Path

```mermaid
flowchart TD
    A[Why Application Structure Matters] --> B[Responsibilities and Boundaries]
    B --> C[Separation of Concerns]
    C --> D[Modules and Packages]
    D --> E[Route Handlers and Controllers]
    E --> F[Business Logic]
    F --> G[Data Access]
    G --> H[Application Layers]
    H --> I[Dependencies and Dependency Direction]
    I --> J[Cohesion]
    J --> K[Coupling]
    K --> L[The Request Lifecycle]
    L --> M[Refactoring Existing Code]
```

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Area | Suggested time |
|---|---|
| Why application architecture matters | 1 day |
| Responsibilities and separation of concerns | 2 days |
| Modules and application layers | 2 days |
| Dependencies, cohesion and coupling | 2 days |
| Refactoring exercises | 2–3 days |
| Project and checkpoint | 2–3 days |
| **Total** | **2–3 weeks** |

---

## How This Builds on Previous Folders

| Previous folder | What it contributes |
|---|---|
| `01-programming` | Functions, modules, and program organization |
| `02-terminal` | Running and inspecting applications |
| `03-files-and-data` | Working with structured information |
| `04-git` | Managing code changes and history |
| `05-databases` | SQL, relational modeling, and persistence |
| `06-first-server` | HTTP handlers and request processing |
| `07-networking` | Understanding communication between computers |
| `08-http-deep-dive` | Understanding HTTP messages and behavior |
| `09-api-development` | Designing useful API interfaces |
| `10-application-architecture` | Organizing the internal implementation of those APIs |

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | 13 lessons from single-file pain to refactoring without changing behavior |
| `design/` | 5 architectural reasoning exercises before moving code around |
| `examples/` | 6 progressive Python examples showing an app evolving from 1 file to clean layers |
| `exercises/` | 7 refactoring exercises that preserve external API behavior |
| `projects/` | Refactoring the Task Management API from `09-api-development` |
| `debugging/` | 6 structural bugs (circular imports, duplicated logic, regressions) to fix |
| `checkpoint.md` | Self-check questions and an end-to-end single-file refactoring challenge |

---

## Where This Leads

Once your application has identifiable responsibilities and clear module boundaries, a natural next step follows: **Testing and Quality Assurance**.

With separated business logic and data access, you can test individual rules in isolation, write integration tests for API endpoints, and verify that future changes don't break existing behavior.
