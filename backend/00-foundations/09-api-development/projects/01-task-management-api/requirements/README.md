# Project Requirements: Task Management API

*`00-foundations/09-api-development/projects/01-task-management-api/requirements/`, part of [Unslop](https://github.com/sage9705/unslop)*

## 1. Database Requirements (SQLite)

Enable foreign keys on every connection:

```sql
PRAGMA foreign_keys = ON;
```

Tables:
- **`users`**: `id` (PK), `name` (TEXT NOT NULL), `email` (TEXT NOT NULL UNIQUE), `created_at` (TEXT NOT NULL)
- **`projects`**: `id` (PK), `owner_id` (INTEGER NOT NULL REFERENCES users(id)), `name` (TEXT NOT NULL), `description` (TEXT), `created_at` (TEXT NOT NULL)
- **`tasks`**: `id` (PK), `project_id` (INTEGER NOT NULL REFERENCES projects(id)), `assignee_id` (INTEGER REFERENCES users(id)), `title` (TEXT NOT NULL), `completed` (INTEGER NOT NULL DEFAULT 0), `priority` (TEXT NOT NULL DEFAULT 'medium'), `created_at` (TEXT NOT NULL)

All SQL queries must use `?` placeholders. Never use string formatting for values or unvalidated `ORDER BY` clauses.

---

## 2. Validation Rules

- **Users (`POST /users`):**
  - `name`: required non-empty string (1–100 chars).
  - `email`: required string containing `@` and `.`, normalized lowercase, unique (`409 CONFLICT` on duplicate).
- **Projects (`POST /projects`):**
  - `name`: required non-empty string (1–150 chars).
  - `owner_id`: required positive integer referencing an existing user (`404` or `400` if user does not exist).
  - `description`: optional string or `null` (max 500 chars).
- **Tasks (`POST /projects/{id}/tasks`, `PATCH /tasks/{id}`):**
  - `title`: required on `POST`, non-empty string (1–200 chars).
  - `priority`: optional (default `"medium"`), must be `"low"`, `"medium"`, or `"high"`.
  - `completed`: optional boolean (default `false`).
  - `assignee_id`: optional integer or `null`; if provided, must reference an existing user.

---

## 3. Pagination, Filtering, and Sorting

- Collection endpoints (`GET /users`, `GET /projects`, `GET /projects/{id}/tasks`) must support `limit` (default `20`, max `100`) and `offset` (default `0`, min `0`).
- `GET /projects/{id}/tasks` must also support:
  - `completed=true|false`
  - `priority=low|medium|high`
  - `sort=id|-id|created_at|-created_at|priority|-priority`

---

## 4. Error Envelope

All `4xx` and `5xx` responses must return:

```json
{
  "error": {
    "code": "ERROR_CODE",
    "message": "Human-readable explanation.",
    "details": {}
  }
}
```

Standard codes: `INVALID_JSON`, `VALIDATION_ERROR`, `INVALID_QUERY`, `NOT_FOUND`, `METHOD_NOT_ALLOWED`, `CONFLICT`, `INTERNAL_ERROR`.
