# Project: Authenticated Task Management API

*`00-foundations/14-authentication-authorization/projects/01-authenticated-task-management-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

Transform the Task Management API from previous folders into a multi-user application with real user accounts, server-side sessions and cookies, role-based permissions, object-level resource ownership, password recovery, and automated security tests.

- [`requirements.md`](./requirements.md) — Functional, security, and testing requirements.
- [`design.md`](./design.md) — Database schema additions (`users`, `sessions`, `password_reset_tokens`, `project_members`) and auth endpoint contracts.
- [`tests/README.md`](./tests/README.md) — Required automated test matrix (14 scenarios).

## Authentication Endpoints

```
POST /auth/register
POST /auth/login
POST /auth/logout
POST /auth/logout-all
GET  /auth/me
POST /auth/password/forgot
POST /auth/password/reset
```

## Protected Resource Endpoints

```
GET    /tasks
POST   /tasks
GET    /tasks/{task_id}
PATCH  /tasks/{task_id}
DELETE /tasks/{task_id}
```

*(Plus project membership and admin user-management routes per your authorization policy.)*
