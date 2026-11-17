# Debugging 04: Database Logic in Handlers

*`00-foundations/10-application-architecture/debugging/04-database-logic-in-handlers/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"We renamed a SQLite column from `is_done` to `completed`, and now our route handler crashes with `sqlite3.OperationalError: no such column: is_done`—and SQL queries are mixed right into `do_GET` and `do_POST`!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks
```

## Expected Behavior

- All SQL queries should live in a dedicated `data_access.py` module, not inside `BaseHTTPRequestHandler`.
- `GET /tasks` and `POST /tasks` should continue returning `completed` as a boolean (`true`/`false`) without the route handler knowing SQLite column names.

## Investigate

1. Open `server.py` and locate every `conn.execute(...)` call.
2. Extract SQLite queries and row serialization into `data_access.py`.
3. Keep `server.py` focused only on HTTP requests/responses.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Move `SELECT` and `INSERT` into `data_access.py` (`fetch_all_tasks(conn)`, `insert_task(conn, title)`) and fix the column name `completed` in one place inside `data_access.py`.

</details>

## Self Check

`curl http://localhost:8000/tasks` returns `200 OK` with `{"items": [{"id": 1, "title": "Initial", "completed": false}]}` and zero SQL remains in `server.py`.
