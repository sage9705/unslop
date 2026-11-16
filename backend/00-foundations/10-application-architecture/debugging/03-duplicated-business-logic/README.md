# Debugging 03: Duplicated Business Logic

*`00-foundations/10-application-architecture/debugging/03-duplicated-business-logic/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"`POST /tasks` rejects priorities like `'urgent'` and trims whitespace from `title`, but `POST /projects/1/tasks` accepts `'urgent'` and saves leading spaces!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"  Read  ","priority":"urgent"}'
curl -i -X POST http://localhost:8000/projects/1/tasks -H "Content-Type: application/json" -d '{"title":"  Read  ","priority":"urgent"}'
```

## Expected Behavior

Both endpoints should enforce the exact same task validation and normalization rules (trimmed `title`, `priority` in `low | medium | high`).

## Investigate

1. Compare `handle_create_task` and `handle_create_project_task` in `server.py`.
2. Notice how validation logic was copy-pasted and drifted out of sync.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Extract one shared `validate_and_normalize_task(data)` helper (or `create_task` service function) and call it from both endpoints.

</details>

## Self Check

Both `POST /tasks` and `POST /projects/1/tasks` reject `"priority": "urgent"` with `400`, and both trim `"  Read  "` to `"Read"`.
