# Email Verification and Account Status

*`00-foundations/14-authentication-authorization/concepts/17-email-verification-and-account-status.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If someone signs up with an email address they don't actually own, should their account immediately have full access?

---

## Account Lifecycle States

An account's existence and its permission to use the app are separate:
- **`pending`:** Registered, awaiting email verification.
- **`active`:** Verified and permitted to sign in and use the API.
- **`suspended`:** Temporarily blocked (e.g., abuse or billing hold).
- **`disabled`:** Permanently deactivated.

Verification uses an expiring, single-use, hashed token just like password reset. In local development, printing the verification link to the terminal serves as a lightweight dev adapter (never pretend that's a production email delivery system).

---

## Where This Shows Up

In `POST /auth/login` and session middleware, checking `user["status"] == "active"` ensures suspended or disabled accounts are blocked immediately.

---

## Try It

What happens if an admin suspends User 5 while User 5 still has an active session cookie? Why must session validation also check `user.status`?

---

## What You Need to Understand

- Track explicit account statuses (`pending`, `active`, `suspended`, `disabled`).
- Check account status both during login and when validating active sessions.

---

## Checkpoint

1. Why should session validation check `user.status`, not just `sessions.revoked_at`?
2. What properties should an email verification token have?
