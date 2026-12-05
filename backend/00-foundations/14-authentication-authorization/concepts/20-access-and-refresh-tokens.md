# Access and Refresh Tokens

*`00-foundations/14-authentication-authorization/concepts/20-access-and-refresh-tokens.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If a JWT cannot be easily revoked before it expires, how do token systems limit the damage of a stolen token without forcing users to type their password every 15 minutes?

---

## The Two-Token Model

1. **Access token (short-lived, e.g. 5–15 minutes):** Sent on every API request (`Authorization: Bearer ...`). If stolen, it expires quickly.
2. **Refresh token (longer-lived, e.g. 7–30 days):** Stored securely on the server (hashed) and used **only** at `POST /auth/refresh` to obtain a fresh access token without re-entering the password.

This keeps the window of a leaked access token small while giving the server control to revoke refresh tokens.

---

## Where This Shows Up

Token-based mobile and SPA clients use short-lived access tokens paired with server-tracked refresh tokens.

---

## Try It

Trace what happens when an access token expires after 10 minutes: which endpoint does the client call, and what does it send?

---

## What You Need to Understand

- Access tokens are short-lived credentials for API calls; refresh tokens are longer-lived credentials used only to get new access tokens.

---

## Checkpoint

1. Why are access tokens kept short-lived?
2. What is the purpose of a refresh token?
