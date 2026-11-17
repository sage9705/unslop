# Debugging 06: Refactoring Breaks Existing Behavior

*`00-foundations/10-application-architecture/debugging/06-refactoring-breaks-existing-behavior/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Before refactoring `POST /tasks` into `routes.py` + `services.py`, it returned `201 Created` with `{\"id\": 1, \"title\": \"Read\", \"completed\": false}`. After refactoring, it returns `200 OK` with `completed: 0`!"

## Reproduce It

Start the refactored server:

```bash
python server.py
```

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Read"}'
```

## Expected Behavior

Refactoring must preserve external behavior:
- Status code must be `201` (not `200`).
- `completed` in JSON must be `false` (boolean, not `0`).

## Investigate

1. Check what status code `server.py` sends after `services.create_task` succeeds.
2. Check how `services.py` (or `data_access`) serializes the `completed` field.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`server.py` sends `200` instead of `201` on creation, and `create_task` returns `completed: 0` instead of `bool(0)` (`False`).

</details>

## Self Check

`curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Read"}'` returns `201 Created` with `"completed": false`.
