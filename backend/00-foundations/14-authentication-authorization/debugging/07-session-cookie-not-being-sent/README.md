# Debugging 07: Session Cookie Not Being Sent

*`00-foundations/14-authentication-authorization/debugging/07-session-cookie-not-being-sent/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Login returns `200 OK` with `Set-Cookie`, yet the browser never sends the `Cookie` header on `GET /tasks`!"

## Reproduce It

Inspect [`server.py`](./server.py) and run:

```bash
python server.py
```

```bash
curl -i -c cookies.txt -X POST http://localhost:8000/auth/login
cat cookies.txt
curl -i -b cookies.txt http://localhost:8000/tasks
```

## Expected Behavior

When `POST /auth/login` sets a session cookie, `GET /tasks` should receive `Cookie: session_id=...` and return `200 OK`.

## Investigate

1. Inspect the `Set-Cookie` header string in [`server.py`](./server.py).
2. Notice `Path=/auth` restricts the browser from sending the cookie to `/tasks` (and `Secure` over plain `http://localhost` can also block HTTP clients like `curl`).

<details>
<summary>Hint, if you're genuinely stuck</summary>

Change `Path=/auth` to `Path=/` so the cookie is sent to all API routes, and only attach `; Secure` when running over HTTPS (not local plain HTTP).

</details>
