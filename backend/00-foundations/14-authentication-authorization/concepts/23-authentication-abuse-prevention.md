# Authentication Abuse Prevention

*`00-foundations/14-authentication-authorization/concepts/23-authentication-abuse-prevention.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do attackers abuse login, registration, and password-reset endpoints—and how do you slow them down?

---

## Common Auth Attacks & Defenses

- **Brute-force / Credential stuffing:** Attackers try thousands of passwords or leaked email/password pairs against `POST /auth/login`.
  - *Defense:* Rate-limit login attempts per IP and per account (`429 Too Many Requests`).
- **Account enumeration:** Probing `/register`, `/login`, or `/password/forgot` to discover valid user emails.
  - *Defense:* Return identical generic messages on `/login` (`Invalid email or password`) and `/password/forgot` (`If an account exists...`).
- **Reset abuse:** Flooding `/password/forgot`.
  - *Defense:* Rate-limit reset requests, expire tokens quickly, and enforce single use.

---

## Where This Shows Up

In `13-application-security/examples/07-basic-rate-limiting/` and `POST /auth/login`, rate limiting protects against automated password guessing.

---

## Try It

List two defenses you would put on `POST /auth/login` and two on `POST /auth/password/forgot`.

---

## What You Need to Understand

- Rate-limit login and password-reset endpoints to block brute-force and spam.
- Use generic responses to prevent account enumeration.

---

## Checkpoint

1. What is credential stuffing?
2. How do generic error messages on `/login` and `/password/forgot` prevent account enumeration?
