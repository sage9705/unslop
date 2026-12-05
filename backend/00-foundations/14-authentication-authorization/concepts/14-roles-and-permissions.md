# Roles and Permissions

*`00-foundations/14-authentication-authorization/concepts/14-roles-and-permissions.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you manage different levels of access—like regular members, project managers, and administrators—without writing messy `if` checks everywhere?

---

## Role-Based Access Control (RBAC)

In **RBAC**, a **role** groups a set of **permissions** (actions):

| Role | Example permissions |
|---|---|
| `member` | Create and manage permitted tasks |
| `project_manager` | Manage tasks and project members |
| `admin` | Manage application-wide users and settings |

In Python, you can represent this with a simple dictionary mapping roles to allowed permission strings:

```python
ROLE_PERMISSIONS = {
    "member": {"tasks:read", "tasks:write"},
    "project_manager": {"tasks:read", "tasks:write", "projects:manage_members"},
    "admin": {"tasks:read", "tasks:write", "projects:manage_members", "users:manage"},
}
```

Checking `has_permission(user["role"], "users:manage")` keeps route handlers clear and easy to audit.

---

## Where This Shows Up

In `examples/10-role-based-access-control/rbac.py` and `debugging/06-admin-permission-applied-incorrectly/`, RBAC blocks members from admin actions while allowing admins.

---

## Try It

Run `examples/10-role-based-access-control/rbac.py` to test member vs. admin permissions.

---

## What You Need to Understand

- A permission is a specific action; a role groups permissions.
- A simple role-to-permissions mapping is enough for most applications—no complex permission engine needed.

---

## Checkpoint

1. What is the relationship between a role and a permission?
2. Why is checking `has_permission(role, "users:manage")` cleaner than checking role names in 20 places?
