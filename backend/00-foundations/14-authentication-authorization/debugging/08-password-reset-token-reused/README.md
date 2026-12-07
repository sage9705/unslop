# Debugging 08: Password Reset Token Reused

*`00-foundations/14-authentication-authorization/debugging/08-password-reset-token-reused/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"A user reset their password once with a reset token, and later someone used the **exact same** reset token a second time to change the password again!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Reset tokens must be **single-use**: once used, `used_at` is recorded and any second attempt with that token must fail (`False` / `400`).

## Investigate

1. Check `reset_password()` in [`main.py`](./main.py).
2. Notice it never sets or checks `used_at`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Check `if record["used_at"] is not None: return False` and set `record["used_at"] = now` upon successful reset.

</details>
