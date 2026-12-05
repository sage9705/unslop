# Design Task 04: Designing an Authorization Policy

*`00-foundations/14-authentication-authorization/design/04-designing-an-authorization-policy.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Build a role-and-permission matrix for `member`, `project_manager`, and `admin` across:
- `GET /tasks`, `POST /tasks`, `GET /tasks/{id}`, `PATCH /tasks/{id}`, `DELETE /tasks/{id}`
- `POST /projects/{id}/members`
- `GET /admin/users`, `PATCH /admin/users/{id}/status`

For every cell, specify **both**:
1. Role permission required.
2. Object-level ownership or `project_members` membership check required.
3. Whether unauthorized access returns `401` (unauthenticated) or `403` (authenticated, forbidden).
