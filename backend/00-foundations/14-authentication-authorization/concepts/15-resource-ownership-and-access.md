# Resource Ownership and Access

*`00-foundations/14-authentication-authorization/concepts/15-resource-ownership-and-access.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

A user has the `member` role and permission `tasks:read`. Does that mean they can read *another* user's private task?

---

## Object-Level Authorization (Ownership & Membership)

Look at this vulnerable code:

```python
task = get_task(task_id)
if task:
    return task
```

This finds the task, but never checks **whose** task it is! Any logged-in member can read any task by guessing `task_id` (**IDOR**).

A safe check verifies **both** the action permission and **ownership or project membership**:
- Does `task.owner_id == current_user.id`?
- Or is `current_user.id` a member in `project_members` for `task.project_id`?
- And `current_user.id` must always come from the verified session—never from `user_id` in the request body.

---

## Where This Shows Up

In `examples/11-resource-ownership/ownership.py` and `debugging/05-user-can-access-another-users-data/`, ownership checks block cross-user access.

---

## Try It

Run `examples/11-resource-ownership/ownership.py` and observe User 2 being denied access to User 1's task.

---

## What You Need to Understand

- Role permissions ("can manage tasks") are not enough—you also need object-level ownership/membership checks ("can manage *this* task").
- Always derive the acting user from the authenticated session context.

---

## Checkpoint

1. Why isn't checking `role == "member"` enough to authorize `GET /tasks/45`?
2. How do `project_members` enable shared projects without exposing every project to every user?
