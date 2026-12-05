# Token-Based Authentication

*`00-foundations/14-authentication-authorization/concepts/18-token-based-authentication.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When a mobile app or another backend service calls your API without a browser cookie jar, how does it authenticate?

---

## Bearer Tokens and the `Authorization` Header

Instead of a browser `Cookie`, token-based clients send a token explicitly in the HTTP `Authorization` header:

```http
Authorization: Bearer example-token-value
```

**Bearer token** literally means: *whoever bears (possesses) this token is granted access.* Therefore it must travel only over HTTPS and be stored securely.

## Sessions vs. Tokens

- **Server-side sessions + `HttpOnly` cookies:** Ideal for browser web apps—automatic cookie handling, instant server-side revocation, no JavaScript access to the token.
- **Bearer tokens:** Useful for mobile apps, CLIs, and service-to-service APIs that don't use browser cookies.

---

## Where This Shows Up

In `design/05-session-vs-token-authentication.md`, you will compare both models and justify why our Task API uses server-side sessions as its primary browser auth.

---

## Try It

Explain why "bearer token" means leaking the token is equivalent to leaking the user's active login.

---

## What You Need to Understand

- Token-based clients send `Authorization: Bearer <token>`.
- Sessions with `HttpOnly` cookies are usually simpler and safer for browser apps; bearer tokens fit mobile/CLI/API clients.

---

## Checkpoint

1. What does "bearer" mean in `Authorization: Bearer <token>`?
2. When are server-side session cookies preferable to bearer tokens?
