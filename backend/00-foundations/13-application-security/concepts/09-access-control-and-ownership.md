# Access Control and Ownership

*`00-foundations/13-application-security/concepts/09-access-control-and-ownership.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If User B guesses or increments an ID in `GET /tasks/45`, what stops them from reading User A's private task?

---

## Object-Level Authorization (IDOR)

```
User A  -->  Project 10  -->  Task 45
User B  -->  Project 20  -->  Task 80
```

If `GET /tasks/45` only runs `SELECT * FROM tasks WHERE id = 45` without checking ownership, User B can read or delete **anyone's** task just by changing the number in the URL. This vulnerability is called **Insecure Direct Object Reference (IDOR)**.

> Knowing a resource's ID does not mean someone is allowed to access it.

Always check ownership (or role/permission) on the server:

```sql
SELECT t.* FROM tasks t
JOIN projects p ON t.project_id = p.id
WHERE t.id = ? AND p.owner_id = ?;
```

---

## Where This Shows Up

In `debugging/04-missing-access-control/`, a route lets any user read or delete another user's task by ID—and you add the ownership check.

---

## Try It

Look at `examples/05-access-control/permissions.py` to see how ownership checks protect both `GET` and `DELETE`.

---

## What You Need to Understand

- Every endpoint accessing user-owned resources must verify ownership on the server.
- Never trust client-supplied `user_id` fields or assume sequential IDs are secret.

---

## Checkpoint

1. What is an Insecure Direct Object Reference (IDOR)?
2. How does checking `owner_id` in your query or service prevent IDOR?
