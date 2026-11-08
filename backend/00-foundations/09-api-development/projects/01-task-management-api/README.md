# Project: Task Management API

*`00-foundations/09-api-development/projects/01-task-management-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

In `06-first-server`, you built a personal task API with basic CRUD in memory. Now you will turn it into a well-designed, SQLite-backed **Task Management API** with multiple related resources, validation, consistent responses, pagination, filtering, sorting, and OpenAPI documentation.

Authentication is not required at this stage—the application can operate with seeded users and explicit `owner_id` / `assignee_id` fields.

---

## Application Resources

```
TASK MANAGEMENT API

Users
  ├── Projects
  │     └── Tasks
  │
  └── Tasks
```

- **Users** own projects and can be assigned tasks.
- **Projects** belong to a user and group related tasks.
- **Tasks** belong to a project (and optionally have an assigned user).

---

## Proposed Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `POST` | `/users` | Create a user |
| `GET` | `/users` | List users (paginated) |
| `GET` | `/users/{id}` | Retrieve a user |
| `POST` | `/projects` | Create a project |
| `GET` | `/projects` | List projects (paginated) |
| `GET` | `/projects/{id}` | Retrieve a project |
| `GET` | `/projects/{id}/tasks` | List project tasks (paginated, filterable, sortable) |
| `POST` | `/projects/{id}/tasks` | Create a task inside a project |
| `GET` | `/tasks/{id}` | Retrieve a task |
| `PATCH` | `/tasks/{id}` | Update a task |
| `DELETE` | `/tasks/{id}` | Delete a task |

---

## Core Requirements

- Validate all incoming JSON requests and query parameters.
- Use consistent JSON response and error structures across every endpoint.
- Use appropriate HTTP status codes (`200`, `201`, `204`, `400`, `404`, `405`, `409`, `500`).
- Handle missing parent or child resources cleanly (`404`).
- Implement `limit`/`offset` pagination on collection endpoints.
- Support filtering (`completed`, `priority`) and allowlisted sorting (`sort`) on task lists.
- Use parameterized SQL queries and `PRAGMA foreign_keys = ON` in SQLite.
- Document the endpoints (see [`api-design/openapi.yaml`](./api-design/openapi.yaml)).

See [`requirements/README.md`](./requirements/README.md) for the full specification.

---

## Suggested Application Structure

As your API grows past a single `server.py` file, you can organize responsibilities like this:

```
task-management-api/
│
├── README.md
├── main.py
│
├── routes/
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
│
├── database/
│   ├── connection.py
│   └── schema.sql
│
├── services/
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
│
├── validation/
│   └── requests.py
│
├── responses/
│   └── errors.py
│
└── api-design/
    └── openapi.yaml
```

This is an introductory organization of responsibilities, not a folder structure you must memorize. Each folder separates one concern: HTTP routing (`routes/`), input checks (`validation/`), business rules (`services/`), SQLite access (`database/`), and error formatting (`responses/`).

---

## Framework Policy

Start with Python's `http.server` and `sqlite3` so you understand every piece of routing, request parsing, validation, SQL parameterization, and response formatting.

Once your server works and you can explain every layer, you may optionally rebuild the same contract using a lightweight framework such as FastAPI to see what boilerplate it automates—and what design decisions remain yours.

---

## Verify

1. Start your server and create a user, a project for that user, and 3 tasks in that project.
2. Confirm creating a task under `/projects/999/tasks` returns `404`.
3. Confirm creating a user with a duplicate email returns `409`.
4. Confirm `GET /projects/1/tasks?completed=false&priority=high&sort=-created_at&limit=2&offset=0` returns filtered, sorted, paginated results.
5. Confirm invalid payloads return `400` with field-level `details`.
