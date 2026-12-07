# Debugging 05: User Can Access Another User's Data

*`00-foundations/14-authentication-authorization/debugging/05-user-can-access-another-users-data/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"User 2 is logged in with a valid session, and when they request `GET /tasks/1` (owned by User 1), the API returns User 1's private task!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Authenticated User 2 must receive `403 Forbidden` when requesting a task owned by User 1.

## Investigate

1. Check `handle_get_task()` in [`main.py`](./main.py).
2. Notice it checks authentication (`current_user is not None`) but never checks object-level ownership (`task["owner_id"] == current_user["id"]`).

<details>
<summary>Hint, if you're genuinely stuck</summary>

After fetching `task`, check `if task["owner_id"] != current_user["id"]: return 403, {"error": "Forbidden"}`.

</details>
