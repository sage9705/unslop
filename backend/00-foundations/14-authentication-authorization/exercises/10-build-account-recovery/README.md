# Exercise 10: Build Account Recovery

*`00-foundations/14-authentication-authorization/exercises/10-build-account-recovery/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Implement `POST /auth/password/forgot` (prints a dev reset link to the terminal and returns a generic `200`) and `POST /auth/password/reset` (verifies hashed, unexpired, unused token, marks `used_at`, updates `password_hash`, and revokes all active sessions).
