# Debugging 06: Broken Resource Relationships

*`00-foundations/09-api-development/debugging/06-broken-resource-relationships/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Clients can create tasks for `project_id: 999` even though project 999 does not exist! And `GET /projects/999/tasks` returns `200 OK` with an empty list instead of `404`."

## Reproduce It

Start the broken server:

```bash
python server.py
```

Run these requests:

```bash
curl -i http://localhost:8000/projects/999/tasks
curl -i -X POST http://localhost:8000/projects/999/tasks -H "Content-Type: application/json" -d '{"title":"Orphan task"}'
```

## Expected Behavior

- `GET /projects/999/tasks` should return `404 Not Found` because project `999` does not exist.
- `POST /projects/999/tasks` should return `404 Not Found` and never insert an orphan task.
- SQLite should enforce `FOREIGN KEY (project_id) REFERENCES projects(id)` with `PRAGMA foreign_keys = ON`.

## Investigate

1. Check `init_db()` in `server.py`—are foreign keys actually enabled in SQLite?
2. Check whether `do_GET` and `do_POST` verify that `project_id` exists in `projects` before querying or inserting into `tasks`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Enable `conn.execute("PRAGMA foreign_keys = ON")` on the SQLite connection, and check `SELECT id FROM projects WHERE id = ?` in both `GET /projects/<id>/tasks` and `POST /projects/<id>/tasks`, returning `404` if missing.

</details>

## Self Check

Both `GET /projects/999/tasks` and `POST /projects/999/tasks` return `404 Not Found`, while `POST /projects/1/tasks` returns `201 Created`.
