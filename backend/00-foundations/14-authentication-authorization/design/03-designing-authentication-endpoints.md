# Design Task 03: Designing Authentication Endpoints

*`00-foundations/14-authentication-authorization/design/03-designing-authentication-endpoints.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Write an endpoint contract table for:
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/logout`
- `POST /auth/logout-all`
- `GET /auth/me`
- `POST /auth/password/forgot`
- `POST /auth/password/reset`

For each endpoint, define:
1. Request body fields & validation rules.
2. Success status code, headers (`Set-Cookie`), and JSON response.
3. Error status codes (`400`, `401`, `403`, `409`, `429`) with non-enumerating messages where required.
