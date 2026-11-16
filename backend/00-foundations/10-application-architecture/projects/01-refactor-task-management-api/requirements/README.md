# Refactoring Requirements: Task Management API

*`00-foundations/10-application-architecture/projects/01-refactor-task-management-api/requirements/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Architectural Checklist

1. **Preserve external behavior:**
   - Every endpoint URL, HTTP method, status code, response field, and error envelope from `09-api-development` must remain unchanged.
2. **Thin route handlers (`routes/`):**
   - Parse HTTP requests, call `services/`, and format HTTP responses.
   - Zero raw SQL queries in route files.
3. **HTTP-independent business logic (`services/`):**
   - No `http.server` imports inside `services/`.
   - Enforce defaults, parent-resource existence, and conflict rules.
4. **Separated data access (`database/`):**
   - Manage SQLite connection, `PRAGMA foreign_keys = ON`, schema initialization, and parameterized queries.
   - Return plain Python dictionaries (`completed` as `bool`).
5. **Reduced duplication:**
   - Centralize JSON error formatting (`responses/errors.py`) and shared validation (`validation/requests.py`).
6. **Clean dependency direction:**
   - `routes` → `services` → `database` (no circular imports, no upward imports).
7. **Incremental verification:**
   - Refactor one module or resource at a time and re-test with `curl` after each step.
