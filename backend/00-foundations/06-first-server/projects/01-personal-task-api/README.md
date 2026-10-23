# Project: Personal Task API

*`00-foundations/06-first-server/projects/01-personal-task-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a personal task API: users can create, read, update, and delete tasks. Each task has an id, title, description, and done status.

## What You Need to Build

1. `GET /tasks`: list all tasks (JSON, 200).
2. `GET /tasks/<id>`: read one task (JSON, 200 or 404).
3. `POST /tasks`: create a task from JSON body with title and optional description (201 or 400).
4. `PUT /tasks/<id>`: replace a task (200 or 404).
5. `PATCH /tasks/<id>`: toggle the done status (200 or 404).
6. `DELETE /tasks/<id>`: remove a task (204 or 404).
7. In-memory task list.
8. Correct status codes, `Content-Type`, and `Content-Length` on all responses.

## Concepts You'll Need

All concepts from `01-why-programs-communicate.md` through `14-python-http-server.md`.

## How to Run

```bash
python server.py
```

Then test with `curl` in another terminal.

## Verify

- `curl http://localhost:8000/tasks` returns a JSON array (200).
- `curl -X POST http://localhost:8000/tasks -d '{"title":"Buy milk"}'` returns 201.
- `curl -X DELETE http://localhost:8000/tasks/1` returns 204.
- `curl http://localhost:8000/tasks/999` returns 404.
