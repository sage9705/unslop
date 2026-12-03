# Password Storage

*`00-foundations/13-application-security/concepts/08-password-storage.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If someone steals your database file, what happens if user passwords were stored as plain text—or even plain SHA-256?

---

## Why Plain Text and Fast Hashes Fail

1. **Plain text:** Anyone who reads the database sees every user's password immediately.
2. **Fast hashes (MD5, SHA-256 without salt):** Attackers can test billions of guesses per second on GPUs, and identical passwords produce identical hashes.

## Slow, Salted Password Hashing

Always use an established, slow, salted password-hashing algorithm:
- **Argon2id** (recommended modern standard)
- **bcrypt**
- **scrypt** or **PBKDF2** (e.g., Python's built-in `hashlib.pbkdf2_hmac` or `hashlib.scrypt` with `os.urandom` salt)

A **salt** is a unique random value per user so two users with the same password get completely different hashes. **Never invent your own hashing or encryption algorithm.**

---

## Where This Shows Up

In `examples/06-password-hashing/passwords.py`, Python's standard-library `hashlib.scrypt` + `secrets.token_bytes` + `hmac.compare_digest` hashes and verifies passwords safely.

---

## Try It

Run `examples/06-password-hashing/passwords.py` and notice that hashing the same password twice produces two different salted hashes.

---

## What You Need to Understand

- Never store passwords in plain text or with fast unsalted hashes like raw SHA-256.
- Use established slow, salted algorithms (Argon2id, bcrypt, scrypt, PBKDF2) and constant-time comparison (`hmac.compare_digest`).

---

## Checkpoint

1. Why is raw SHA-256 unsafe for storing passwords?
2. What is a salt, and why does every user need a unique one?
