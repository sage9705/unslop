# Debugging 03: Expired Sessions Still Work

*`00-foundations/14-authentication-authorization/debugging/03-expired-sessions-still-work/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"A session expired two hours ago, yet requests using its cookie still return `200 OK`!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Any session where `now >= expires_at` (or idle timeout exceeded) must be rejected (`None` / `401`).

## Investigate

1. Inspect `get_session_user()` in [`main.py`](./main.py).
2. Notice the query only checks `WHERE token_hash = ?` without checking `expires_at` or `revoked_at`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Check `session["revoked_at"] is None` and `datetime.fromisoformat(session["expires_at"]) > now` before returning the user.

</details>
