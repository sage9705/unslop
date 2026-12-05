# Logout and Session Invalidation

*`00-foundations/14-authentication-authorization/concepts/11-logout-and-session-invalidation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If a user clicks "Log out" and the browser deletes the cookie, why isn't that enough?

---

## Server-Side Invalidation Is Mandatory

If logout only sends `Set-Cookie: session_id=; Max-Age=0` without updating the database, anyone who previously copied that cookie value can keep using it!

Proper logout does **both**:
1. **Server-side:** Set `revoked_at = now` on that session row in SQLite.
2. **Client-side:** Send `Set-Cookie: session_id=; HttpOnly; Path=/; Max-Age=0` to clear the browser's cookie.

## Logout All & Password Changes

- **`POST /auth/logout-all`:** Sets `revoked_at = now` for **all** active sessions where `user_id = ?`.
- **Password change / reset:** Automatically revoke all existing sessions so a stolen session cannot survive a password reset.

---

## Where This Shows Up

In `examples/08-session-revocation/revocation.py` and `debugging/04-logout-does-not-invalidate-session/`, you will see why server-side revocation stops replay of old cookies.

---

## Try It

Run `examples/08-session-revocation/revocation.py` and confirm a revoked token is rejected even before `expires_at`.

---

## What You Need to Understand

- Deleting the cookie in the browser does not invalidate the session on the server.
- Logout must revoke the session in the database and clear the cookie.
- Password changes and `logout-all` should revoke all active sessions for that user.

---

## Checkpoint

1. Why is clearing the cookie without revoking the server session insecure?
2. When should an application revoke *all* active sessions for a user?
