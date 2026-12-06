# Example 05: Server-Side Sessions

*`00-foundations/14-authentication-authorization/examples/05-server-side-sessions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Creates unpredictable session tokens with `secrets.token_urlsafe(32)`, stores only their `SHA-256` hash in SQLite, and resolves requests back to `user_id`.

## How to Run

```bash
python sessions.py
```
