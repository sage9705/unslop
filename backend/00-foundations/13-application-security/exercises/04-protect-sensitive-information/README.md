# Exercise 04: Protect Sensitive Information

*`00-foundations/13-application-security/exercises/04-protect-sensitive-information/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

An endpoint returns `dict(row)` from `SELECT * FROM users`, exposing `password_hash` and `reset_token`, and returns `traceback.format_exc()` on `500` errors.

## What You Need to Build

1. Replace `SELECT *` with explicit column lists (`SELECT id, name, email, created_at`) and an explicit serializer function.
2. Update the `500` handler to log the traceback server-side and return a generic `INTERNAL_ERROR` JSON object.
3. Write a `unittest` check asserting `"password_hash"` is never in the response dictionary.
