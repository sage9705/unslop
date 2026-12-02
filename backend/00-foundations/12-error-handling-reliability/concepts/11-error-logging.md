# Error Logging

*`00-foundations/12-error-handling-reliability/concepts/11-error-logging.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If you hide internal details from HTTP error responses, how do *you* (the developer) find out what actually went wrong?

---

## Client Response vs. Application Log

```
CLIENT RESPONSE
500 Internal Server Error
{"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred."}}

APPLICATION LOG (server-side)
2026-12-01 21:00:00 ERROR [tasks] Failed to create task (project_id=8): sqlite3.OperationalError: database is locked
Traceback (most recent call last):
  ...
```

The client gets a safe, generic message. Developers get the full diagnostic context in the **application log**.

---

## Using Python's `logging` Module

Prefer `logging` over `print()`:
- **Severity levels:** `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`.
- **Timestamps and module names** built in.
- **`logger.exception(...)`:** Automatically records the full traceback inside an `except` block.

```python
import logging

logger = logging.getLogger(__name__)

try:
    save_task(conn, data)
except sqlite3.Error:
    logger.exception("Database failure while creating task for project_id=%s", project_id)
    raise
```

**Never log secrets:** Keep passwords, API tokens, and authorization headers out of log messages.

---

## Where This Shows Up

In `examples/07-error-logging/main.py`, Python's `logging` module records structured context and tracebacks for `ERROR` events while keeping user output clean.

---

## Try It

Run `examples/07-error-logging/main.py` and inspect the formatted log output.

---

## What You Need to Understand

- Logs are for developers; HTTP error responses are for clients.
- Use Python's `logging` module with appropriate severity levels (`WARNING`, `ERROR`) and useful context (IDs, operation name), never secrets.

---

## Checkpoint

1. Why is `logging.exception(...)` better than `print(e)` in a server?
2. Name two things that belong in logs and two things that must never be logged.
