# Exercise 08: Work with Related Resources

*`00-foundations/09-api-development/exercises/08-work-with-related-resources/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A task belongs to a project. Expose that relationship cleanly in both your API endpoints and SQLite schema.

## What You Need to Build

Create a SQLite-backed server with `PRAGMA foreign_keys = ON` and two tables: `projects` and `tasks` (`project_id REFERENCES projects(id)`).

Implement:
1. `POST /projects` and `GET /projects`
2. `GET /projects/<id>` (returns `404` if missing)
3. `GET /projects/<id>/tasks` (returns `404` if project `<id>` does not exist; otherwise returns tasks in that project)
4. `POST /projects/<id>/tasks` (returns `404` if project `<id>` does not exist; otherwise validates `title` and creates the task under that project)
5. `GET /tasks/<id>` and `PATCH /tasks/<id>` (top-level access to any task)

## Concepts You'll Need

- [`13-working-with-related-resources.md`](../../concepts/13-working-with-related-resources.md)

## Verify

```bash
curl -i -X POST http://localhost:8000/projects -H "Content-Type: application/json" -d '{"name":"Launch"}'
curl -i -X POST http://localhost:8000/projects/1/tasks -H "Content-Type: application/json" -d '{"title":"Write docs"}'
curl -i http://localhost:8000/projects/1/tasks
curl -i http://localhost:8000/projects/999/tasks
```

Confirm `POST /projects/999/tasks` and `GET /projects/999/tasks` both return `404`.
