# Design Task 02: Designing a Session System

*`00-foundations/14-authentication-authorization/design/02-designing-a-session-system.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## Your Task

Design the server-side `sessions` table and lifecycle rules:
1. Define columns for `sessions` (`id`, `user_id`, `token_hash`, `created_at`, `last_seen_at`, `expires_at`, `revoked_at`) with foreign key to `users(id)`.
2. Specify how tokens are generated (`secrets.token_urlsafe(32)`) and hashed (`SHA-256`) before storage.
3. Choose concrete lifetimes for **idle timeout** (e.g., 2 hours) and **absolute expiration** (e.g., 7 days).
4. Define exact cookie attributes (`HttpOnly`, `Secure`, `SameSite=Lax`, `Path=/`).
5. Specify when sessions are rotated or revoked (login, logout, logout-all, password change/reset).
