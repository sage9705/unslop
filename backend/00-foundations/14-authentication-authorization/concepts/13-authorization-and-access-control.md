# Authorization and Access Control

*`00-foundations/14-authentication-authorization/concepts/13-authorization-and-access-control.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Once the server knows *who* made the request (`current_user`), how does it decide *what* that user is allowed to do?

---

## Deny by Default

A reliable authorization model **denies access by default** and grants access only when an explicit rule passes:
- Can `current_user` view this task?
- Can `current_user` update or delete this project?
- Can `current_user` list all users in the system?

Remember: **hiding a button in the frontend UI is not access control.** Anyone can send `DELETE /users/5` with `curl`. Every permission rule must be enforced on the server.

---

## Where This Shows Up

In `design/04-designing-an-authorization-policy.md`, you will write an explicit permission matrix before implementing checks in code.

---

## Try It

For `DELETE /projects/4`, list what checks must pass before the server executes `DELETE FROM projects`.

---

## What You Need to Understand

- Authorization decides whether an authenticated user may perform a specific action on a specific resource.
- Deny by default and enforce every rule on the server.

---

## Checkpoint

1. What does "deny by default" mean?
2. Why is disabling an admin button in React/HTML not a security control?
