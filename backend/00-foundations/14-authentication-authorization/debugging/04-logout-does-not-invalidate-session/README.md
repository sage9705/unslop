# Debugging 04: Logout Does Not Invalidate Session

*`00-foundations/14-authentication-authorization/debugging/04-logout-does-not-invalidate-session/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"After calling `POST /auth/logout`, if someone replays the old `Cookie: session_id=...` header, `GET /auth/me` still returns `200 OK`!"

## Reproduce It

```bash
python server.py
```

```bash
curl -i -X POST http://localhost:8000/auth/logout -H "Cookie: session_id=demo-tok"
curl -i http://localhost:8000/auth/me -H "Cookie: session_id=demo-tok"
```

## Expected Behavior

`POST /auth/logout` must revoke the session on the server (`revoked_at = now` / remove from active sessions) **and** clear the cookie, so replaying the old cookie returns `401`.

## Investigate

1. Check `do_POST` for `/auth/logout` in [`server.py`](./server.py).
2. Notice it sends `Set-Cookie: session_id=; Max-Age=0` without revoking `SESSIONS[token]`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Extract `session_id` from the `Cookie` header during `/auth/logout` and mark `SESSIONS[token]["revoked"] = True` (and reject revoked sessions in `/auth/me`).

</details>
