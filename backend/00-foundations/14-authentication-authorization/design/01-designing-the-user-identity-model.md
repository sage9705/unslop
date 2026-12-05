# Design Task 01: Designing the User Identity Model

*`00-foundations/14-authentication-authorization/design/01-designing-the-user-identity-model.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Design the SQLite tables for user identity and account status:
1. Define columns, types, and constraints (`PRIMARY KEY`, `UNIQUE`, `NOT NULL`, `CHECK`) for `users` (`id`, `email`, `password_hash`, `role`, `status`, `created_at`, `updated_at`).
2. Explain why `projects.owner_id` references `users.id` rather than `users.email`.
3. Define which `status` values exist (`pending`, `active`, `suspended`, `disabled`) and which ones are allowed to sign in.
4. List which fields are safe to return in `GET /auth/me` vs. which must stay hidden.
