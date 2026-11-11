# Design Task 02: Drawing Module Boundaries

*`00-foundations/10-application-architecture/design/02-drawing-module-boundaries.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

You have a single-file Task Management API (`app.py`) with:
- User routes & rules (`POST /users`, `GET /users`, `GET /users/{id}`)
- Project routes & rules (`POST /projects`, `GET /projects`, `GET /projects/{id}`)
- Task routes & rules (`GET /projects/{id}/tasks`, `POST /projects/{id}/tasks`, `GET /tasks/{id}`, `PATCH /tasks/{id}`, `DELETE /tasks/{id}`)
- Validation helpers
- SQLite connection & queries
- JSON error formatting

---

## Your Task

On paper or in Markdown, propose a module layout **before** writing code:

1. List the modules you would create (e.g., `main.py`, `routes.py`, `services.py`, `data_access.py`, `validation.py`, or resource-grouped modules).
2. For each module, write a **one-sentence responsibility statement**.
3. Check **cohesion**: does every module have one clear theme, or did you create a `utils.py` dumping ground?
4. Check **simplicity**: are there any unnecessary abstract classes or empty wrapper files? If so, remove them.

---

## Next Step

Move to [`03-organizing-an-application.md`](./03-organizing-an-application.md).
