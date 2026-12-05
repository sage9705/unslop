# Example 01: User Registration

*`00-foundations/14-authentication-authorization/examples/01-user-registration/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Validates registration input, normalizes email, hashes the password with `scrypt`, enforces uniqueness in SQLite, and returns a safe user dict without `password_hash`.

## How to Run

```bash
python register.py
```
