# Debugging 01: Passwords Stored in Plaintext

*`00-foundations/14-authentication-authorization/debugging/01-passwords-stored-in-plaintext/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"We inspected our SQLite `users` table and saw every user's actual password sitting in plaintext!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Passwords must be hashed with a slow, salted algorithm (`hashlib.scrypt` + random 16-byte salt) before storing, and verified using `hmac.compare_digest`.

## Investigate

1. Check `register_user()` in [`main.py`](./main.py).
2. Notice the `password` column stores the raw password string directly.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Rename the column to `password_hash`, hash with `hashlib.scrypt` + `secrets.token_bytes(16)` on registration, and verify by re-hashing with the stored salt.

</details>
