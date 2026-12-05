# Token Expiration and Revocation

*`00-foundations/14-authentication-authorization/concepts/21-token-expiration-and-revocation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when a JWT expires, or when a user logs out of a JWT-based system?

---

## Validation and Revocation Limits

Every JWT validation must verify:
1. Signature using an **explicitly permitted algorithm** (never accept `"alg": "none"`).
2. `exp` (expiration) — reject expired tokens!
3. `iss` / `aud` claims where configured.

## Why JWT Logout Isn't Automatic

Because a stateless JWT is valid until `exp`, deleting it on the client **does not invalidate it** if someone copied it. That is why:
- Access tokens must be short-lived.
- Refresh tokens should be **rotated** on each use (issue a new refresh token and revoke the old one; if an old rotated refresh token is reused, revoke the whole token family!).
- When instant logout/revocation is a primary requirement, **server-side sessions** are simpler and stronger.

---

## Where This Shows Up

In `examples/14-token-expiration/token_expiry.py` and `debugging/09-expired-jwt-still-accepted/`, missing `exp` verification lets expired tokens keep working.

---

## Try It

Run `examples/14-token-expiration/token_expiry.py` and verify expired tokens are rejected.

---

## What You Need to Understand

- Always verify signature, allowed algorithm, and `exp` on every JWT.
- Stateless JWTs stay valid until `exp` unless backed by server-side revocation or short lifetimes + refresh-token rotation.

---

## Checkpoint

1. Why does deleting a JWT on the client not immediately revoke it?
2. What is refresh-token reuse detection?
