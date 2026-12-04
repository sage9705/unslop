# Debugging 04: Missing Access Control

*`00-foundations/13-application-security/debugging/04-missing-access-control/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"User 2 can read and delete User 1's private task just by requesting `/tasks/1`!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

`get_task(task_id, current_user_id)` must verify `task["owner_id"] == current_user_id` and deny access (`403 Forbidden`) when User 2 requests User 1's task.

## Investigate

1. Inspect `get_task()` in [`main.py`](./main.py).
2. Notice `current_user_id` is passed in but never checked against `task["owner_id"]`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Add `if task["owner_id"] != current_user_id: return 403, {"error": "Forbidden"}` before returning the task.

</details>

## Self Check

Running `main.py` shows User 1 gets `200` for Task 1, while User 2 gets `403`.
