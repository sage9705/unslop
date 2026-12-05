# Session Creation and Management

*`00-foundations/14-authentication-authorization/concepts/09-session-creation-and-management.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How should session identifiers be generated and stored so an attacker cannot guess or steal them from a database leak?

---

## Generating Unpredictable Tokens

Never use sequential integers (`1`, `2`, `3`) or `random.randint()` for session IDs—an attacker could guess another user's session in seconds.

Use Python's cryptographically secure `secrets` module:

```python
raw_token = secrets.token_urlsafe(32)
```

## Storing a Hash of the Session Token

Just like passwords, if someone reads a database backup, raw session tokens would let them hijack every active session. Instead:
1. Send `raw_token` to the client in `Set-Cookie`.
2. Store `token_hash = hashlib.sha256(raw_token.encode()).hexdigest()` in the `sessions` table.
3. On each request, hash the incoming cookie's token and look up `WHERE token_hash = ?`.

*(Because `raw_token` already has 256 bits of cryptographic entropy, a fast SHA-256 hash is safe for lookup—unlike low-entropy user passwords.)*

---

## Where This Shows Up

In `examples/05-server-side-sessions/sessions.py`, `secrets.token_urlsafe(32)` creates the cookie token while `token_hash` is stored in SQLite.

---

## Try It

Run `examples/05-server-side-sessions/sessions.py` and notice the cookie value differs from the `token_hash` stored in SQLite.

---

## What You Need to Understand

- Generate session tokens with `secrets.token_urlsafe(32)`.
- Store `SHA-256(token)` in the database so raw bearer tokens aren't sitting in backups.

---

## Checkpoint

1. Why must session IDs never be sequential integers?
2. Why is SHA-256 acceptable for hashing a high-entropy `secrets.token_urlsafe(32)` session token, even though it is unsafe for user passwords?
