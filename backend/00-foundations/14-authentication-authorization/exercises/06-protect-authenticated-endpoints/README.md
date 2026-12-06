# Exercise 06: Protect Authenticated Endpoints

*`00-foundations/14-authentication-authorization/exercises/06-protect-authenticated-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Create a shared `_require_authenticated_user()` helper that reads the `session_id` cookie, validates the active session and `user.status == "active"`, and protects `GET /auth/me`, `GET /tasks`, and `POST /tasks` (returning `401` when unauthenticated).
