# Example 07: Related Resources

*`00-foundations/09-api-development/examples/07-related-resources/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Exposes a `projects` and `tasks` relationship using SQLite foreign keys (`PRAGMA foreign_keys = ON`), supporting both nested (`/projects/<id>/tasks`) and top-level (`/tasks/<id>`) endpoints.

## Concepts It Demonstrates

- [`13-working-with-related-resources.md`](../../concepts/13-working-with-related-resources.md)
- [`09-error-handling.md`](../../concepts/09-error-handling.md)

## How to Run

```bash
python server.py
```

Test projects and their tasks:

```bash
curl http://localhost:8000/projects
curl http://localhost:8000/projects/1/tasks
curl -i -X POST http://localhost:8000/projects/1/tasks -H "Content-Type: application/json" -d '{"title":"Deploy API"}'
curl -i http://localhost:8000/projects/999/tasks
curl -i http://localhost:8000/tasks/1
```

## Try Changing

- Add `DELETE /projects/<id>` and decide whether deleting a project should fail (`409`) if it still has tasks or cascade-delete them.
