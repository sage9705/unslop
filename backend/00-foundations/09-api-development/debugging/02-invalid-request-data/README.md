# Debugging 02: Invalid Request Data

*`00-foundations/09-api-development/debugging/02-invalid-request-data/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Our task API lets clients create tasks with blank titles and nonsense priorities, and crashes with a 500 error if someone sends malformed JSON."

## Reproduce It

Start the broken server:

```bash
python server.py
```

Run these requests:

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"   ","priority":"mega","completed":"maybe"}'
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":'
```

## Expected Behavior

- Empty/whitespace-only `title` should be rejected with `400`.
- Invalid `priority` (anything outside `low`, `medium`, `high`) should be rejected with `400`.
- Non-boolean `completed` should be rejected with `400`.
- Malformed JSON should return `400` instead of crashing the handler.

## Investigate

1. Trace `do_POST` in `server.py`.
2. Notice where `json.loads()` is called without error handling.
3. Notice that no field validation runs before appending to `TASKS`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Wrap `json.loads()` in `try...except json.JSONDecodeError`, then validate `title`, `priority`, and `completed` before creating the task.

</details>

## Self Check

Send the malformed JSON and invalid task payloads again; both should return `400 Bad Request` with a clear JSON error.
