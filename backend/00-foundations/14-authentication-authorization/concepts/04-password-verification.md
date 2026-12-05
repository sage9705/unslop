# Password Verification

*`00-foundations/14-authentication-authorization/concepts/04-password-verification.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If you never store the plaintext password, how do you check whether a user typed the right password at login?

---

## Hashing vs. Encryption vs. Plaintext

- **Plaintext:** Stored as-is. Completely unsafe.
- **Encryption:** Reversible with a key—if an attacker steals the key and DB, all passwords are exposed.
- **Password hashing:** One-way transformation using a slow, salted algorithm (**Argon2id**, **bcrypt**, **scrypt**, or **PBKDF2**). You cannot "decrypt" a hash back to the password.

## How Verification Works

1. Look up the user's stored `password_hash` (which includes its unique random salt).
2. Run the exact same hashing algorithm on the **submitted** password using that **same salt**.
3. Compare the resulting hash with the stored hash using a constant-time comparison (`hmac.compare_digest` or the library's `verify()` function).

**Never invent your own hashing algorithm or use raw `SHA-256` for passwords.**

---

## Where This Shows Up

In `examples/02-password-hashing/hashing.py` and `examples/03-password-verification/verify.py`, Python's `hashlib.scrypt` + `hmac.compare_digest` demonstrates safe hashing and verification.

---

## Try It

Run `examples/03-password-verification/verify.py` with both a matching password and a wrong password.

---

## What You Need to Understand

- Password hashing is one-way; verification re-hashes the candidate password with the stored salt and compares in constant time.
- Always use established algorithms (Argon2id, bcrypt, scrypt, PBKDF2).

---

## Checkpoint

1. Why is password hashing preferred over password encryption?
2. Why should password verification use constant-time comparison?
