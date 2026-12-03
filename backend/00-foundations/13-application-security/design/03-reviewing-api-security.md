# Design Task 03: Reviewing API Security

*`00-foundations/13-application-security/design/03-reviewing-api-security.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Review these proposed Task API endpoints before implementation:
- `GET /tasks?search=...&sort=...`
- `GET /tasks/{id}`
- `POST /users`
- `DELETE /projects/{id}`

## Your Task

For each endpoint, list:
1. **What could go wrong security-wise?** (SQL injection in `search`/`sort`, IDOR on `GET /tasks/{id}`, unlimited signups on `POST /users`, unauthorized delete on `DELETE /projects/{id}`).
2. **What concrete server-side control prevents it?** (Parameterized `LIKE`, allowlisted `sort`, ownership check `owner_id == current_user_id`, rate limit).

## Next Step

Move to [`04-basic-threat-modeling.md`](./04-basic-threat-modeling.md).
