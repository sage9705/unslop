# Project Requirements: Authenticated Task Management API

*`00-foundations/14-authentication-authorization/projects/01-authenticated-task-management-api/requirements.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## A. User Registration and Identity
- Register with `email` and `password`.
- Generate immutable `users.id`, enforce lowercase normalized `email` uniqueness (`409` on duplicate).
- Hash passwords with an established slow, salted algorithm (`scrypt` / `argon2` / `bcrypt`).
- Track `status` (`pending`, `active`, `suspended`, `disabled`) and `role` (`member`, `project_manager`, `admin`).
- Never return `password_hash` in any API response.

## B. Login and Server-Side Sessions
- Verify credentials on `POST /auth/login` with generic `401 Invalid email or password` on failure.
- Generate unpredictable session tokens (`secrets.token_urlsafe(32)`), store `SHA-256(token)` in `sessions.token_hash`.
- Send session ID via `Set-Cookie` (`HttpOnly; SameSite=Lax; Path=/`, plus `Secure` in HTTPS production). Never put session tokens in URLs.
- Enforce both idle timeout (`last_seen_at`) and absolute expiration (`expires_at`), plus `revoked_at`.
- `POST /auth/logout` revokes the current session in SQLite and clears the cookie.
- `POST /auth/logout-all` revokes all active sessions for the current user.

## C. Authorization & Resource Ownership
- Roles: `member`, `project_manager`, `admin`.
- All permission and ownership checks run on the server using `current_user` from the verified session—never from client-supplied `user_id`.
- A user cannot read, update, or delete another user's private task or project by guessing its ID (`403 Forbidden`).

## D. Account Recovery
- `POST /auth/password/forgot` returns a generic `200` (no account enumeration) and prints a dev reset link to the terminal.
- `POST /auth/password/reset` validates a hashed, expiring, single-use token, updates `password_hash`, marks `used_at`, and revokes all active sessions.

## E. Audit & Abuse Prevention
- Rate-limit `POST /auth/login` and `POST /auth/password/forgot` (`429 Too Many Requests`).
- Record authentication audit events (`login_succeeded`, `login_failed`, `logout`, `password_reset`) without logging passwords or tokens.
