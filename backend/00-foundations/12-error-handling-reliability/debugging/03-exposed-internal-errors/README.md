# Debugging 03: Exposed Internal Errors

*`00-foundations/12-error-handling-reliability/debugging/03-exposed-internal-errors/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When something fails in our API, clients receive full Python tracebacks, file paths, and SQLite error strings!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks
```

## Expected Behavior

- Log the full traceback on the server using `logging.exception(...)`.
- Return a safe, generic `500` JSON error (`{"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred."}}`) with zero internal details.

## Investigate

1. Check the `except Exception:` block in [`server.py`](./server.py).
2. Notice `traceback.format_exc()` and `str(exc)` being serialized into the HTTP response.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Replace `traceback.format_exc()` in the JSON body with `logging.exception("Failed handling GET /tasks")` and return the generic `INTERNAL_ERROR` envelope.

</details>

## Self Check

`curl -i http://localhost:8000/tasks` returns `500` with no file paths, SQL, or traceback in the body, while the server console logs the full error.
