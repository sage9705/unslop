# How Cookies Work

*`00-foundations/14-authentication-authorization/concepts/08-how-cookies-work.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How does a browser automatically store a session identifier and send it back on future requests?

---

## `Set-Cookie` and `Cookie` Headers

When login succeeds, the server sends a `Set-Cookie` response header:

```http
Set-Cookie: session_id=opaque-random-value; HttpOnly; Secure; SameSite=Lax; Path=/
```

The browser stores that cookie and automatically sends it back on matching requests:

```http
Cookie: session_id=opaque-random-value
```

## Security Attributes

- **`HttpOnly`:** Prevents JavaScript (`document.cookie`) from reading the cookie—protecting it from XSS.
- **`Secure`:** Browser only sends the cookie over HTTPS (omit only on local `http://localhost` development).
- **`SameSite=Lax` (or `Strict`):** Protects against cross-site request forgery (CSRF) by restricting when cross-site requests include the cookie.
- **`Path=/` & `Max-Age` / `Expires`:** Controls which URLs receive the cookie and how long the browser keeps it.

---

## Where This Shows Up

In `examples/06-secure-session-cookies/server.py`, login sets `HttpOnly; SameSite=Lax; Path=/` and `GET /me` reads the `Cookie` header.

---

## Try It

Look at `debugging/07-session-cookie-not-being-sent/` to see how a wrong `Path` or `Secure` flag stops a client from sending a cookie.

---

## What You Need to Understand

- Cookies carry the opaque session identifier between browser and server.
- Always set `HttpOnly`, `SameSite=Lax` (or `Strict`), `Path=/`, and `Secure` in HTTPS production.

---

## Checkpoint

1. What does the `HttpOnly` attribute protect against?
2. What does `SameSite=Lax` help prevent?
