# Application Security Checkpoint

*`00-foundations/13-application-security/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, go back to the relevant file in `concepts/` or `design/` and spend more time there.

The bar is simple: you should be able to spot common vulnerabilities (SQL injection, IDOR, leaked secrets, exposed errors, missing rate limits), explain how they can be abused, and fix them cleanly.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first:

1. What is application security (Confidentiality, Integrity, Availability)?
2. What is a trust boundary?
3. What is an attack surface?
4. Why can't incoming data—even from your own frontend—automatically be trusted?
5. What is SQL injection, and how do parameterized queries prevent it?
6. What is XSS, and how does context-aware output encoding help?
7. What is CSRF, and how does it differ from CORS?
8. What is the difference between authentication and authorization?
9. Why must passwords be hashed with slow, salted algorithms instead of plain text or raw SHA-256?
10. What is resource ownership (and IDOR)?
11. Why should applications load secrets from environment variables, and why isn't deleting a committed secret in a new commit enough?
12. What does least privilege mean?
13. Why should internal error details not be returned to clients?
14. What problem does rate limiting solve?
15. What are the five steps of a basic threat model?

---

## Part 2: Secure an Insecure API

Take [`exercises/08-review-an-insecure-api/insecure_api.py`](./exercises/08-review-an-insecure-api/insecure_api.py) (or an intentionally vulnerable version of your Task Management API).

Independently:

1. **Identify the trust boundaries** and untrusted inputs.
2. **Inspect all SQL queries** and replace unsafe string interpolation with parameterized `?` queries.
3. **Review input validation** and enforce strict types, lengths, and allowlists.
4. **Inspect error responses** and remove leaked tracebacks/paths.
5. **Identify sensitive data exposure** (`password`, `password_hash`, `reset_token`) and exclude it via explicit serializers.
6. **Add resource ownership checks** so one user cannot read or modify another user's tasks.
7. **Remove hardcoded secrets** and load configuration from environment variables.
8. **Add basic rate limiting** (`429`) on sensitive endpoints.
9. **Write `unittest` security tests** proving each vulnerability is fixed.

---

## Part 3: Explain the Risks

Close your editor. For each fix you made in Part 2, explain *how* the original code could have been abused and *why* your change prevents it.

---

## What's Next

Now that you understand the security risks around identity, passwords, and permissions, you're ready for **`14-authentication-and-authorization`**—where you will implement user registration, password verification, login/logout, sessions, cookies, tokens, and authorization policies from scratch.
