# Exercise 05: Create Server-Side Sessions

*`00-foundations/14-authentication-authorization/exercises/05-create-server-side-sessions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Extend your `sessions` SQLite table to create sessions with `secrets.token_urlsafe(32)`, store `SHA-256(token)` as `token_hash`, enforce `expires_at` and idle `last_seen_at`, and set `HttpOnly; SameSite=Lax; Path=/` cookies on login.
