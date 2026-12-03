# Authentication vs. Authorization

*`00-foundations/13-application-security/concepts/07-authentication-vs-authorization.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If a user has signed in to your application, does that mean they should be allowed to perform every action?

---

## Two Separate Questions

| Concept | Question | Example |
|---|---|---|
| **Authentication** | Who are you? | Verifying email + password or session token (`401 Unauthorized` if missing/invalid) |
| **Authorization** | What are you allowed to do? | Checking if you own Project 10 or have admin role (`403 Forbidden` if denied) |

Proving who you are (**authentication**) does not grant permission (**authorization**) to read or delete someone else's data.

*(Full login, session, and token implementation is covered in `14-authentication-and-authorization`.)*

---

## Where This Shows Up

In `examples/05-access-control/permissions.py`, an authenticated user (`user_id=2`) is still blocked from accessing `user_id=1`'s project.

---

## Try It

For each HTTP status code (`401` vs. `403`), state whether it represents an authentication failure or an authorization failure.

---

## What You Need to Understand

- Authentication verifies identity; authorization checks permissions.
- Checking identity without checking permissions leaves data exposed to any logged-in user.

---

## Checkpoint

1. What is the difference between authentication and authorization?
2. Which HTTP status code corresponds to "not logged in" vs. "logged in, but not permitted"?
