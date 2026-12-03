# Secrets and Configuration

*`00-foundations/13-application-security/concepts/11-secrets-and-configuration.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens if you write `DATABASE_PASSWORD = "my-secret-password"` directly in `config.py` and push it to GitHub?

---

## Keeping Secrets Out of Source Code

Hardcoded secrets in code get copied to every clone, CI log, and backup—and **stay in Git history even if you delete the line in a later commit**!

Instead:
1. Read secrets from **environment variables** (`os.environ["API_SECRET"]`).
2. Locally, store development secrets in a `.env` file and add `.env` to `.gitignore` before your first commit.
3. If a secret is ever committed or leaked, **rotate (revoke and replace) it immediately**—deleting the line from code is not enough.

---

## Where This Shows Up

In `examples/04-secure-configuration/config.py` and `debugging/03-hardcoded-secrets/`, you will see how to load configuration from environment variables and fail fast if a required secret is missing.

---

## Try It

Look at `examples/04-secure-configuration/config.py` and run it with and without the required environment variable set.

---

## What You Need to Understand

- Never hardcode passwords, API keys, or signing secrets in source code.
- Use environment variables (and gitignored `.env` files locally).
- If a secret is committed to Git, rotate it—removing it in a new commit leaves it in history.

---

## Checkpoint

1. Why isn't deleting a hardcoded password in a new commit enough after pushing to Git?
2. How should an application load secrets at runtime?
