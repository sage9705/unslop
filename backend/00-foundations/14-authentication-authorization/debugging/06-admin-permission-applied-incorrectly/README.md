# Debugging 06: Admin Permission Applied Incorrectly

*`00-foundations/14-authentication-authorization/debugging/06-admin-permission-applied-incorrectly/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"An ordinary `member` user can call `list_all_users()` and `suspend_user()`, even though those should be admin-only!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Only users with the `"admin"` role (or `"users:manage"` permission) should be allowed (`200`); `"member"` users must receive `403 Forbidden`.

## Investigate

1. Check `list_all_users()` in [`main.py`](./main.py).
2. Notice the inverted/missing role condition (`user["role"] in {"member", "admin"}` or only checking `user is not None`).

<details>
<summary>Hint, if you're genuinely stuck</summary>

Check `if current_user.get("role") != "admin": return 403, {"error": "Forbidden"}` (or use `has_permission(current_user["role"], "users:manage")`).

</details>
