# Password Reset and Account Recovery

*`00-foundations/14-authentication-authorization/concepts/16-password-reset-and-account-recovery.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How can a user who forgot their password regain access safely without letting anyone else reset their account?

---

## Safe Password Reset Flow

1. **Request reset (`POST /auth/password/forgot`):**
   - Return a generic `200 OK` ("If an account exists, a reset link has been sent") whether or not the email exists—avoiding account enumeration.
2. **Generate a secure token:**
   - Use `secrets.token_urlsafe(32)`.
   - Store only `SHA-256(token)` in `password_reset_tokens` with a short `expires_at` (e.g., 15–30 minutes).
   - Invalidate previous unused reset tokens for that user.
3. **Complete reset (`POST /auth/password/reset`):**
   - Hash the submitted token, verify it exists, `expires_at > now`, and `used_at IS NULL`.
   - Mark `used_at = now` (**single-use**!).
   - Hash and save the new password.
   - **Revoke all existing sessions** for that user.

---

## Where This Shows Up

In `examples/12-password-reset/reset.py` and `debugging/08-password-reset-token-reused/`, reset tokens are hashed, time-limited, and single-use.

---

## Try It

Run `examples/12-password-reset/reset.py` and confirm a reset token works once and fails on reuse.

---

## What You Need to Understand

- Password reset tokens must be unpredictable, hashed in storage, short-lived, and single-use.
- Resetting a password must revoke all active sessions.
- Never reveal whether an email is registered in the `/forgot` response.

---

## Checkpoint

1. Why must password reset tokens be single-use and short-lived?
2. Why should all active sessions be revoked after a password reset?
