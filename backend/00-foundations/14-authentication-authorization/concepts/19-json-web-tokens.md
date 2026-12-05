# JSON Web Tokens (JWT)

*`00-foundations/14-authentication-authorization/concepts/19-json-web-tokens.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What is a JSON Web Token (JWT), and what does its three-part structure actually contain?

---

## Three Encoded Sections

A JWT looks like `header.payload.signature` (three Base64URL-encoded sections separated by dots):

1. **Header:** Token type (`JWT`) and signing algorithm (e.g., `HS256`).
2. **Payload:** JSON **claims** such as:
   - `sub` (subject / user ID)
   - `iss` (issuer)
   - `aud` (audience)
   - `exp` (expiration timestamp)
3. **Signature:** Cryptographic signature allowing the server to verify the token was not tampered with.

## Crucial Rule: Signed Is NOT Encrypted

A standard signed JWT can be **Base64-decoded and read by anyone**! Never put passwords, secrets, or sensitive personal data inside a JWT payload.

*(Always use an established library with an explicitly allowed algorithm list—never invent your own JWT signing code.)*

---

## Where This Shows Up

In `examples/13-jwt-authentication/jwt_demo.py`, you can inspect the decoded header and payload of a JWT and verify its signature and claims.

---

## Try It

Run `examples/13-jwt-authentication/jwt_demo.py` and see how easily the payload is decoded even without the secret key.

---

## What You Need to Understand

- A JWT has a Header, Payload (claims like `sub`, `iss`, `aud`, `exp`), and Signature.
- Signed JWTs are integrity-protected, **not** secret—anyone can read the payload.

---

## Checkpoint

1. What are the three parts of a JWT?
2. Why shouldn't you store sensitive data inside a standard JWT payload?
