# Project: Refactor the Task Management API

*`00-foundations/10-application-architecture/projects/01-refactor-task-management-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

Take the Task Management API you built in `09-api-development` (or start from a single-file `app.py` containing all users, projects, and tasks routes) and reorganize it into clear, cohesive modules **without changing any external API behavior**.

---

## Starting Point

```
task-api/
└── app.py
```

Currently `app.py` mixes:
- HTTP route definitions
- request validation
- user, project, and task business rules
- SQLite queries
- JSON response and error formatting

---

## Target Structure (Suggested)

```
task-api/
│
├── main.py
│
├── routes/
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
│
├── services/
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
│
├── database/
│   ├── connection.py
│   └── schema.sql
│
├── validation/
│   └── requests.py
│
└── responses/
    └── errors.py
```

You do not have to copy this exact folder tree—what matters is that you can justify why each module exists and show clean one-way dependencies.

---

## Important Restriction

Do **not** introduce complex enterprise abstractions just for show. Avoid:
- abstract base classes or generic repository interfaces
- dependency injection containers
- service factories
- deep class hierarchies

Plain Python functions, modules, and explicit parameters are all you need.

---

## Verify

Before touching any code, record baseline `curl` outputs for every endpoint (`POST /users`, `GET /users`, `POST /projects`, `GET /projects/{id}/tasks`, `POST /projects/{id}/tasks`, `PATCH /tasks/{id}`, `DELETE /tasks/{id}`, plus `400`, `404`, and `409` error cases).

After refactoring, re-run every `curl` check and confirm identical status codes, headers, and JSON shapes. See [`requirements/README.md`](./requirements/README.md) for the full checklist.
