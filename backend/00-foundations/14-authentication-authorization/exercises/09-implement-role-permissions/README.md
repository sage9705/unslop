# Exercise 09: Implement Role Permissions

*`00-foundations/14-authentication-authorization/exercises/09-implement-role-permissions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Add a `ROLE_PERMISSIONS` mapping (`member`, `project_manager`, `admin`) and protect `GET /admin/users` and `PATCH /admin/users/{id}/status` with an explicit permission check (`users:manage`). Verify a `member` receives `403` while an `admin` receives `200`.
