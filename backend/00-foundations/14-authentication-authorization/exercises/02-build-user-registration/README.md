# Exercise 02: Build User Registration

*`00-foundations/14-authentication-authorization/exercises/02-build-user-registration/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Implement `POST /auth/register` in Python:
1. Validate `email` and `password` (min 8 chars).
2. Normalize `email` to lowercase.
3. Hash the password with `hashlib.scrypt` + random 16-byte salt.
4. Return `201` without `password_hash`, and `409` on duplicate email.
