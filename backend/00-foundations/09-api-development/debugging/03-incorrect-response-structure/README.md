# Debugging 03: Incorrect Response Structure

*`00-foundations/09-api-development/debugging/03-incorrect-response-structure/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Our frontend breaks when switching between `GET /tasks` and `GET /tasks/1`—the same task has different field names, `completed` comes back as `0` instead of `false`, and `GET /users/1` leaks `password_hash`!"

## Reproduce It

Start the broken server:

```bash
python server.py
```

Compare these three responses:

```bash
curl http://localhost:8000/tasks
curl http://localhost:8000/tasks/1
curl http://localhost:8000/users/1
```

## Expected Behavior

- `GET /tasks` and `GET /tasks/1` should use identical field names (`id`, `title`, `completed`, `created_at`) and return `completed` as a JSON boolean (`true`/`false`).
- `GET /users/1` must never include `password_hash`.

## Investigate

1. Compare how `GET /tasks` builds its JSON vs. `GET /tasks/1`.
2. Check how SQLite boolean columns (`0`/`1`) are serialized.
3. Check which columns `GET /users/1` selects and returns.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Create a `serialize_task(row)` helper and a `serialize_user(row)` helper, and use them in both list and single-item endpoints.

</details>

## Self Check

Confirm `GET /tasks` items and `GET /tasks/1` have the exact same keys and types, and `GET /users/1` omits `password_hash`.
