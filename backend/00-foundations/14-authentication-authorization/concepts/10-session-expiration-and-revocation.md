# Session Expiration and Revocation

*`00-foundations/14-authentication-authorization/concepts/10-session-expiration-and-revocation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Why shouldn't a session stay valid forever—and how do idle limits, maximum lifetimes, and rotation work?

---

## Two Kinds of Expiration

1. **Idle expiration (`last_seen_at`):** If a user stops using the app for e.g. 2 hours (or 7 days), the session expires.
2. **Absolute expiration (`expires_at`):** A hard maximum lifetime (e.g. 30 days from creation) after which the user must sign in again—even if they were active daily.

## Revocation and Rotation

- **Revocation (`revoked_at`):** Immediately invalidates a session (on logout, password change, or suspected compromise).
- **Session rotation:** Issue a **new** session ID (and revoke the old one) upon login and privilege changes so an old pre-login identifier cannot be reused (preventing session fixation).

---

## Where This Shows Up

In `examples/07-session-expiration/expiry.py` and `debugging/03-expired-sessions-still-work/`, you will see both `expires_at` and idle-timeout checks enforced during session lookup.

---

## Try It

Run `examples/07-session-expiration/expiry.py` and verify an expired session is rejected.

---

## What You Need to Understand

- Sessions need both idle timeouts and absolute `expires_at` lifetimes.
- Always check `revoked_at IS NULL` and `expires_at > now` on every session lookup.
- Rotate session IDs on login and privilege changes.

---

## Checkpoint

1. What is the difference between idle expiration and absolute expiration?
2. Why should a session identifier be rotated after login?
