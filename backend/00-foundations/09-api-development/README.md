# 09 - API Development

*`00-foundations/09-api-development/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

This section teaches how to design and build clean, predictable HTTP APIs.

In `06-first-server`, you built a task manager with endpoints that retrieve, create, update, and delete tasks. In `08-http-deep-dive`, you learned how HTTP messages, methods, status codes, and headers work.

Simply making endpoints work does not automatically mean the API is well designed. Consider two possible approaches for the same task manager:

**Approach A**
```
GET  /getAllTasks
GET  /getTask?id=12
POST /createNewTask
POST /removeTask?id=12
```

**Approach B**
```
GET    /tasks
GET    /tasks/12
POST   /tasks
PATCH  /tasks/12
DELETE /tasks/12
```

Both can be implemented to perform similar operations. However, Approach B follows consistent, resource-oriented conventions: nouns in the URL, HTTP methods to express the action, and predictable paths for collections and individual items.

Here you will learn why API design matters and how to build interfaces that other programs can use reliably.

---

## The Central Mental Model

An API is the interface between a client and an application.

```
CLIENT
  Browser, mobile application, or another service
        |
        |  Requests and responses
        v
API INTERFACE
  Endpoints, methods, validation, and response rules
        |
        v
APPLICATION
  Business rules and application logic
        |
        v
DATABASE
  Persistent application data
```

Clients never talk to your database directly. They talk to your API. The API decides what operations are allowed, what data is accepted, what data is returned, and how errors are communicated.

---

## What You'll Learn

- What an API exposes to its clients.
- How to identify and model resources.
- How to design meaningful, consistent endpoints.
- How HTTP methods relate to application operations.
- How to validate incoming data.
- How to design consistent responses.
- How to communicate errors clearly.
- How to handle collections (pagination, filtering, sorting) and related resources.
- How to handle repeated requests safely.
- How to define API contracts, document an API, and version it.

---

## Learning Path

```mermaid
flowchart TD
    A[What Is an API] --> B[Designing API Resources]
    B --> C[Resource Identifiers and URLs]
    C --> D[REST and Resource-Oriented Design]
    D --> E[Mapping HTTP Methods to Operations]
    E --> F[Designing API Endpoints]
    F --> G[Request Validation]
    G --> H[Response Design]
    H --> I[Error Handling]
    I --> J[API Error Responses]
    J --> K[Pagination]
    K --> L[Filtering and Sorting]
    L --> M[Working with Related Resources]
    M --> N[Idempotency and Repeated Requests]
    N --> O[API Contracts]
    O --> P[API Documentation]
    P --> Q[API Versioning]
```

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Area | Suggested time |
|---|---|
| API fundamentals and resource design | 2 days |
| Endpoint and HTTP method design | 1–2 days |
| Validation and response design | 2–3 days |
| Error handling | 1–2 days |
| Pagination, filtering and sorting | 2–3 days |
| API documentation and contracts | 1–2 days |
| Project and checkpoint | 3–4 days |
| **Total** | **2–3 weeks** |

---

## How This Builds on Previous Folders

| Previous folder | What it contributes |
|---|---|
| `01-programming` | Writing Python programs and organizing logic |
| `02-terminal` | Running and inspecting programs |
| `03-files-and-data` | Understanding data representation and persistence |
| `04-git` | Tracking code and schema changes |
| `05-databases` | Designing tables, relationships, and SQL queries |
| `06-first-server` | Receiving requests and returning responses |
| `07-networking` | Understanding communication between computers |
| `08-http-deep-dive` | Understanding HTTP messages, methods, status codes, and headers |
| `09-api-development` | Designing useful interfaces around application functionality |

The important transition is that you now understand not only how to exchange HTTP messages, but also how to design the functionality and rules those messages represent.

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | 17 core lessons covering API design from resources to versioning |
| `design/` | 4 interface-design exercises to practice thinking before coding |
| `examples/` | 8 small, focused Python reference implementations and an OpenAPI spec |
| `exercises/` | 9 hands-on exercises moving from design to implementation and review |
| `projects/` | Extending the task manager into a full Task Management API with SQLite |
| `debugging/` | 6 broken API scenarios to investigate and fix |
| `checkpoint.md` | Self-check questions and an independent library API build |

---

## Where This Leads

After this module, you will have built a working API with multiple resources, validation, pagination, filtering, and error handling. As more endpoints and business rules are added, a new question emerges:

*How do we organize the application so that it remains understandable as it grows?*

That leads directly into `10-application-architecture`, where you will explore separation of concerns, modules, handlers, services, and data-access layers using the API you built here.
