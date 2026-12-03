# Sensitive Data and Information Disclosure

*`00-foundations/13-application-security/concepts/13-sensitive-data-and-information-disclosure.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What hidden information can an API accidentally leak in normal responses or error messages?

---

## What Must Never Leak

Even without an SQL injection, APIs frequently leak sensitive data by returning too much:
- `password_hash`, reset tokens, or session IDs in `GET /users/1`
- Internal database flags or private emails of other users
- Stack traces, file paths, library versions, or SQL queries in `500` responses

Always **explicitly select and serialize** only the fields the client needs (`{"id": u["id"], "name": u["name"]}`), and keep diagnostic tracebacks in server logs only.

---

## Where This Shows Up

In `examples/03-safe-error-responses/server.py` and `debugging/02-sensitive-information-exposure/`, you will see how `SELECT *` and raw tracebacks leak data—and how explicit serializers prevent it.

---

## Try It

Inspect `debugging/02-sensitive-information-exposure/server.py` and list every sensitive field it accidentally returns.

---

## What You Need to Understand

- Never return `password_hash`, tokens, or internal stack traces in API responses.
- Explicitly whitelist response fields instead of returning `dict(row)` from `SELECT *`.

---

## Checkpoint

1. Why is `dict(row)` after `SELECT * FROM users` risky in an API response?
2. Name three sensitive items that must never appear in HTTP error responses.
