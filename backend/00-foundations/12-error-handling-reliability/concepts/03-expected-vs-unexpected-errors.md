# Expected vs. Unexpected Errors

*`00-foundations/12-error-handling-reliability/concepts/03-expected-vs-unexpected-errors.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Should a missing task ID and a broken SQL query be handled the same way?

---

## Two Very Different Categories

### Expected Failures
Situations your application **anticipates** as part of normal operation:
- Invalid user input (empty `title`, invalid `priority`)
- Missing record (`GET /tasks/999`)
- Duplicate unique value (`POST /users` with an existing email)
- Missing optional resource

You handle these **deliberately**—returning `400`, `404`, or `409` with a clear message.

### Unexpected Failures
Situations your application **did not anticipate**:
- A `KeyError` or `AttributeError` from a bug in your code
- A corrupted SQLite database file or syntax error in SQL
- Out-of-memory or disk-full errors

You should **not** disguise an unexpected failure as a validation error or `200 OK`. Log the full diagnostic details on the server and return a safe `500 Internal Server Error`.

---

## Where This Shows Up

In `exercises/03-investigate-unexpected-errors/`, you will separate anticipated client errors (`4xx`) from unexpected bugs (`5xx`).

---

## Try It

Classify each as **expected** or **unexpected**:
1. Client sends `{"title": ""}` to `POST /tasks`.
2. `services.py` raises `NameError: name 'task_id' is not defined`.
3. Client requests `DELETE /tasks/999`.

---

## What You Need to Understand

- Expected failures are predictable domain/client cases (`4xx`).
- Unexpected failures are bugs or system failures (`5xx`) that must be logged and never silently hidden.

---

## Checkpoint

1. Give two examples of expected failures and two examples of unexpected failures.
2. Why shouldn't unexpected exceptions be caught and turned into `400 Bad Request`?
