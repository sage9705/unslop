# Fail Fast vs. Recover

*`00-foundations/12-error-handling-reliability/concepts/15-fail-fast-vs-recover.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When an error happens, should your application try to recover and continue, or stop immediately?

---

## Knowing When to Stop vs. Recover

**Fail fast (stop immediately):**
- Missing required configuration or database schema on startup → crash loudly at boot so you notice immediately instead of failing mysteriously 2 hours later.
- Invalid client input → reject immediately with `400 Bad Request` before running business logic.
- Unexpected programming bug (`TypeError`, `KeyError`) → do not disguise it as success; log it and fail the request with `500`.

**Recover (handle and continue):**
- A temporary network glitch on an idempotent read → retry up to 3 times.
- One optional enrichment step fails → skip the optional part and finish the core request.

> Recovering from a failure means handling it cleanly. Hiding a failure means pretending it didn't happen.

---

## Where This Shows Up

In `exercises/09-review-error-handling/`, you will review code that "recovers" from every exception by returning `{"ok": true}`—and explain why failing fast is safer.

---

## Try It

Decide **fail fast** or **recover** for each:
1. `DATABASE_PATH` environment variable is missing on server startup.
2. Client sends `{"title": ""}` to `POST /tasks`.
3. Fetching an optional weather widget times out.

---

## What You Need to Understand

- Fail fast on bad startup config, invalid input, and unexpected bugs.
- Recover only when you have a genuine, safe fallback or bounded retry.

---

## Checkpoint

1. Why should missing required configuration fail at startup rather than using a broken fallback?
2. What is the difference between recovering from an error and hiding an error?
