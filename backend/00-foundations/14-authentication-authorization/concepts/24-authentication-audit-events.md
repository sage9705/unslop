# Authentication Audit Events

*`00-foundations/14-authentication-authorization/concepts/24-authentication-audit-events.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If someone suspects unauthorized access to an account, how can you trace what happened without leaking secrets into logs?

---

## Application Logs vs. Security Audit Events

- **Application logs:** Technical diagnostics for developers (errors, stack traces, query timings).
- **Security audit events:** Structured records of who did what identity/access action and when:
  - `login_succeeded` / `login_failed`
  - `logout` / `logout_all`
  - `password_changed` / `password_reset_requested` / `password_reset_completed`
  - `session_revoked` / `account_suspended` / `role_changed`

## Never Log Credentials

Never write plaintext passwords, session tokens, `token_hash`, access/refresh tokens, or password-reset tokens into logs or audit tables! Log `user_id`, `event_type`, `timestamp`, and `ip_address` (where appropriate).

---

## Where This Shows Up

In `projects/01-authenticated-task-management-api/`, logging auth audit events gives you visibility into logins, logouts, and password resets.

---

## Try It

Design a small `audit_events` schema or log line for `login_failed`—what fields should it include, and what must it exclude?

---

## What You Need to Understand

- Record key identity lifecycle events (`login_succeeded`, `login_failed`, `logout`, `password_reset`, `role_changed`).
- Never log passwords, session IDs, or reset/access tokens.

---

## Checkpoint

1. What is the difference between general application logs and security audit events?
2. Name four values that must never appear in authentication audit logs.
