# Exercise 07: Implement Logout

*`00-foundations/14-authentication-authorization/exercises/07-implement-logout/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Implement `POST /auth/logout` (sets `revoked_at` on the current session and clears the cookie with `Max-Age=0`) and `POST /auth/logout-all` (revokes all active sessions for `current_user["id"]`). Verify with `curl` or `unittest` that the old cookie returns `401` immediately after logout.
