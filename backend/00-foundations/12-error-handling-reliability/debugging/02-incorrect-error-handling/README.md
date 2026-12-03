# Debugging 02: Incorrect Error Handling

*`00-foundations/12-error-handling-reliability/debugging/02-incorrect-error-handling/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When `GET /tasks/1` hits a broken SQL query, the server returns `404 Not Found: Task not found` instead of `500 Internal Server Error`!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks/1
```

## Expected Behavior

- Only a genuinely missing row (`row is None`) should return `404 Not Found`.
- A `sqlite3.OperationalError` (broken SQL / missing table) is an **unexpected** server error and must be logged and return `500 INTERNAL_ERROR`.

## Investigate

1. Check `get_task_from_db()` in [`server.py`](./server.py).
2. Notice how `except Exception:` turns a `sqlite3.OperationalError` into `None`, tricking `do_GET` into returning `404`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Remove `except Exception: return None` from `get_task_from_db()` so `sqlite3.Error` propagates to `do_GET`'s `500` handler + logger.

</details>

## Self Check

`curl -i http://localhost:8000/tasks/1` returns `500` (and logs the traceback on the server), not `404`.
