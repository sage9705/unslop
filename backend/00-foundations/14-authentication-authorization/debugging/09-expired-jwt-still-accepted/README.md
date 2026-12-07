# Debugging 09: Expired JWT Still Accepted

*`00-foundations/14-authentication-authorization/debugging/09-expired-jwt-still-accepted/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"A JWT whose `exp` claim expired in the past still passes `verify_jwt()`!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

`verify_jwt()` must check `payload["exp"] > now` (and reject tokens missing `exp`) so expired tokens are never accepted.

## Investigate

1. Inspect `verify_jwt()` in [`main.py`](./main.py).
2. Notice it verifies the HMAC signature, then returns `payload` without checking `exp`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Check `exp = payload.get("exp")` and reject if `not isinstance(exp, (int, float)) or exp <= now`.

</details>
