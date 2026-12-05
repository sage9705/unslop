# Authentication Middleware and Dependencies

*`00-foundations/14-authentication-authorization/concepts/12-authentication-middleware-and-dependencies.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you protect 15 endpoints without copying and pasting 20 lines of cookie parsing and session lookup into every route?

---

## Centralizing Request Authentication

Write one shared helper (or middleware/dependency) that:
1. Reads the `Cookie` header (or `Authorization` header).
2. Looks up and validates the session (active, not expired, not revoked).
3. Loads the user account and checks `status == 'active'`.
4. Returns `current_user`—or returns `401 Unauthorized` immediately if authentication fails.

```python
user = self._require_authenticated_user()
if user is None:
    return  # 401 already sent!
```

Now every protected route stays 5–10 lines and cannot accidentally forget an expiry or revocation check.

---

## Where This Shows Up

In `examples/09-authentication-dependencies/server.py`, a single `_require_user()` method protects `/tasks` and `/me` consistently.

---

## Try It

Read `examples/09-authentication-dependencies/server.py` and see how `_require_user()` keeps handlers clean.

---

## What You Need to Understand

- Centralize session lookup and `401` handling in one shared dependency/middleware helper.
- Avoid duplicating cookie parsing and expiry checks across endpoints.

---

## Checkpoint

1. What bug risk appears when every endpoint manually copies session-lookup code?
2. What does an authentication dependency return when the session is valid vs. invalid?
