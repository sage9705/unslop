# Exercise 03: Implement Password Verification

*`00-foundations/14-authentication-authorization/exercises/03-implement-password-verification/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Write `verify_password(password, stored_hash)` using `hashlib.scrypt` and `hmac.compare_digest`, plus `unittest` tests verifying right passwords pass, wrong passwords fail, and malformed stored hashes fail safely.
