# User Registration

*`00-foundations/14-authentication-authorization/concepts/03-user-registration.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What steps must happen safely when a new user registers an account?

---

## The Registration Flow

1. **Validate input:** Check required `email` format and password rules (e.g., minimum length).
2. **Normalize email:** `email.strip().lower()`.
3. **Check uniqueness:** Look up existing account (and enforce `UNIQUE` in SQLite).
4. **Hash password:** Hash with a slow, salted algorithm (never store plaintext).
5. **Persist account:** Insert user with initial `status` and timestamps.
6. **Return safe response:** `201 Created` with `id`, `email`, `status`—**never** return `password_hash`.

## Avoiding Account Enumeration

If a public endpoint says `"Email already exists"`, attackers can probe which emails are registered. Depending on your threat model, either return a generic conflict/notice or handle duplicate checks carefully without leaking extra account details.

---

## Where This Shows Up

In `examples/01-user-registration/register.py`, you will see validation, email normalization, password hashing, and safe response serialization together.

---

## Try It

Run `examples/01-user-registration/register.py` and confirm `password_hash` is stored in SQLite but omitted from the returned user dict.

---

## What You Need to Understand

- Registration validates input, normalizes email, hashes the password, enforces uniqueness, and omits `password_hash` from responses.

---

## Checkpoint

1. What are the 6 steps of user registration?
2. Why should you normalize emails to lowercase before checking uniqueness?
