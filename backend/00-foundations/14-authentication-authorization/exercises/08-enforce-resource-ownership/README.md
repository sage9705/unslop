# Exercise 08: Enforce Resource Ownership

*`00-foundations/14-authentication-authorization/exercises/08-enforce-resource-ownership/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Update `GET /tasks/{id}`, `PATCH /tasks/{id}`, and `DELETE /tasks/{id}` so `current_user` comes strictly from the verified session and access is denied (`403`) unless the user owns the task or is a member of its project. Write `unittest` tests proving User B cannot access User A's task.
