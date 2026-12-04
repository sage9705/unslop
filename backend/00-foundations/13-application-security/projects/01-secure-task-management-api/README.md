# Project: Secure Task Management API

*`00-foundations/13-application-security/projects/01-secure-task-management-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

Review and harden your Task Management API from the previous modules across database queries, input handling, object-level access control, secrets/sensitive data, rate limiting, and security tests.

*(For access-control checks in this project, use a controlled test identity header or parameter supplied by your test setup—full password login and session tokens come in `14-authentication-and-authorization`.)*

---

## Suggested Structure

```
secure-task-api/
│
├── main.py
│
├── routes/
│   ├── users.py
│   ├── projects.py
│   └── tasks.py
│
├── services/
│   ├── projects.py
│   └── tasks.py
│
├── database/
│   ├── connection.py
│   └── schema.sql
│
├── security/
│   ├── access_control.py
│   ├── validation.py
│   └── rate_limit.py
│
├── config/
│   └── settings.py
│
└── tests/
    └── security/
```

See [`requirements/README.md`](./requirements/README.md) for the complete security checklist.
