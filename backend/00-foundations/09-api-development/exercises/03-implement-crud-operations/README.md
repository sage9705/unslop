# Exercise 03: Implement CRUD Operations

*`00-foundations/09-api-development/exercises/03-implement-crud-operations/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Connect HTTP methods to real application operations on a `/notes` resource.

## What You Need to Build

Create `server.py` using Python's `http.server` that manages an in-memory list of notes (`id`, `title`, `body`, `pinned`):

1. `GET /notes` → `200 OK` returning `{"items": [...]}`.
2. `GET /notes/<id>` → `200 OK` or `404 Not Found`.
3. `POST /notes` → `201 Created` with `Location: /notes/<id>`.
4. `PATCH /notes/<id>` → `200 OK` updating only provided fields (`title`, `body`, `pinned`).
5. `DELETE /notes/<id>` → `204 No Content` with an empty body, or `404 Not Found`.

## Concepts You'll Need

- [`05-mapping-http-methods-to-operations.md`](../../concepts/05-mapping-http-methods-to-operations.md)
- [`06-designing-api-endpoints.md`](../../concepts/06-designing-api-endpoints.md)
- [`08-response-design.md`](../../concepts/08-response-design.md)

## Verify

```bash
curl -i -X POST http://localhost:8000/notes -H "Content-Type: application/json" -d '{"title":"First note","body":"Hello"}'
curl -i -X PATCH http://localhost:8000/notes/1 -H "Content-Type: application/json" -d '{"pinned":true}'
curl -i http://localhost:8000/notes/1
curl -i -X DELETE http://localhost:8000/notes/1
curl -i http://localhost:8000/notes/1
```

Confirm the sequence returns `201`, `200`, `200`, `204`, and `404`.
