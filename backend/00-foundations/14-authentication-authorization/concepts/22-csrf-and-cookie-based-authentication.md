# CSRF and Cookie-Based Authentication

*`00-foundations/14-authentication-authorization/concepts/22-csrf-and-cookie-based-authentication.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Because browsers automatically attach cookies to requests, how do you stop another website from triggering `POST /tasks/1/delete` on your user's behalf?

---

## Defending Cookie Auth Against CSRF

1. **`SameSite=Lax` or `SameSite=Strict`:** Tells modern browsers not to attach the session cookie on cross-site `POST`/`PATCH`/`DELETE` requests.
2. **CSRF tokens:** For state-changing requests (`POST`, `PATCH`, `DELETE`), require an unpredictable token in a custom header (e.g., `X-CSRF-Token`) or form field that a third-party site cannot read.
3. **Never use `GET` for state changes:** `GET` must be safe (read-only).

Remember: **CORS is not CSRF protection.** A cross-site HTML form `POST` does not need a CORS preflight to reach your server.

---

## Where This Shows Up

All state-changing endpoints using cookie sessions (`/auth/logout`, `POST /tasks`, `DELETE /tasks/{id}`) rely on `SameSite` cookies and/or CSRF tokens.

---

## Try It

Explain why changing `DELETE /tasks/1` to `GET /tasks/1/delete` makes CSRF trivial (an `<img>` tag on another site can trigger a `GET`!).

---

## What You Need to Understand

- Cookie-based auth requires CSRF protection (`SameSite` cookies + CSRF tokens on state-changing requests).
- CORS does not replace CSRF protection.

---

## Checkpoint

1. Why does cookie-based authentication need CSRF protection while `Authorization: Bearer` headers generally do not?
2. Why is `SameSite=Lax` + CSRF tokens stronger than relying on CORS headers?
