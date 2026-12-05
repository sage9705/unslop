# The Login Process

*`00-foundations/14-authentication-authorization/concepts/05-the-login-process.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens step-by-step when a user submits their email and password to `POST /auth/login`?

---

## Six Steps of Login

1. **Receive and validate credentials:** Check `email` and `password` are present non-empty strings.
2. **Look up the account:** Find user by normalized `email`.
3. **Verify the password:** Compare submitted password against `user.password_hash`.
4. **Check account status:** Reject `suspended` or `disabled` accounts (`403`).
5. **Establish a session:** Generate a fresh, unpredictable session identifier and store the session record.
6. **Return login response:** Set the session cookie (`Set-Cookie`) and return safe user info (`200 OK`).

## Generic Error Messages

If either the email is unknown **or** the password is wrong, return the **exact same** generic message (`401 Invalid email or password`). Telling an attacker `"Email not found"` vs. `"Wrong password"` leaks which emails exist in your system.

---

## Where This Shows Up

In `examples/04-login-and-authentication/login.py`, both an unknown email and a wrong password return the same `401` error.

---

## Try It

Look at `debugging/02-login-always-fails/` to investigate a realistic bug where valid credentials keep failing.

---

## What You Need to Understand

- Login verifies credentials, checks account status, creates a session, and sets a cookie.
- Always return the same generic `401` message for unknown emails and wrong passwords.

---

## Checkpoint

1. List the six steps of `POST /auth/login`.
2. Why shouldn't login tell the caller whether the email or the password was wrong?
