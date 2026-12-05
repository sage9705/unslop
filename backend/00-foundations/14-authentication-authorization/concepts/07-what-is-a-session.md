# What Is a Session?

*`00-foundations/14-authentication-authorization/concepts/07-what-is-a-session.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How does the server remember that a user signed in across dozens of subsequent HTTP requests?

---

## Server-Managed Authentication State

A **session** is a server-side record representing a temporary authenticated login:

```
Session
-------
id
user_id
token_hash
created_at
last_seen_at
expires_at
revoked_at
```

Notice:
- A session is **not** the user account—one user can have multiple active sessions (laptop, phone).
- Because the session lives in your database, the server stays in full control: it can inspect, expire, or revoke any session immediately.

---

## Where This Shows Up

In `examples/05-server-side-sessions/sessions.py`, sessions are stored in SQLite and resolved back to a `user_id`.

---

## Try It

Run `examples/05-server-side-sessions/sessions.py` and inspect the fields stored for a session.

---

## What You Need to Understand

- A session is temporary server-side authentication state linked to a `user_id`.
- Storing sessions on the server lets you expire or revoke access at any time.

---

## Checkpoint

1. Why can one user have multiple rows in the `sessions` table?
2. What advantage does storing session state on the server give you?
