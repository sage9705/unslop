# Debugging 05: Unsafe Error Responses

*`00-foundations/13-application-security/debugging/05-unsafe-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When an error occurs on `/tasks`, the API returns the internal SQL query and file path to the client!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks
```

## Expected Behavior

Log the exception internally with `logging.exception(...)` and return a generic `500` JSON error (`{"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred."}}`).

## Investigate

1. Check `do_GET` in [`server.py`](./server.py).
2. Notice internal error details being written directly into the HTTP response body.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Log with `logging.exception(...)` on the server and return a static `INTERNAL_ERROR` JSON object without `str(exc)`.

</details>

## Self Check

`curl -i http://localhost:8000/tasks` returns `500` with zero SQL or file paths in the body.
