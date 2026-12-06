# Example 06: Secure Session Cookies

*`00-foundations/14-authentication-authorization/examples/06-secure-session-cookies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

An HTTP server that sets an `HttpOnly; SameSite=Lax; Path=/` cookie on `POST /auth/login` and reads the `Cookie` header on `GET /auth/me`.

## How to Run

```bash
python server.py
```

```bash
curl -i -c cookies.txt -X POST http://localhost:8000/auth/login
curl -i -b cookies.txt http://localhost:8000/auth/me
```
