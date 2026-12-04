# Exercise 05: Secure Application Configuration

*`00-foundations/13-application-security/exercises/05-secure-application-configuration/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A project has `DB_PASSWORD = "prod-password-123"` hardcoded in `settings.py` and no `.gitignore` entry for `.env`.

## What You Need to Build

1. Move `DB_PASSWORD` and `API_SECRET` out of `settings.py` into environment variables (`os.environ`).
2. Fail fast on startup if a required secret is missing or empty.
3. Add `.env` to `.gitignore` and create a `.env.example` with placeholder values (`API_SECRET=change-me`).
4. Explain why rotating the leaked password is still required if it was ever committed to Git.
