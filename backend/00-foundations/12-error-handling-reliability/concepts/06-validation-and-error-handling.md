# Validation and Error Handling

*`00-foundations/12-error-handling-reliability/concepts/06-validation-and-error-handling.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do input validation and exception handling work together?

---

## Four Distinct Steps

When a client sends:

```json
{
  "title": "",
  "priority": "unknown"
}
```

Four distinct steps happen:
1. **Validating incoming data:** Checking types, lengths, and allowed values (`validate_task(data)`).
2. **Signaling the failure:** Returning a structured validation error (or raising a custom `ValidationError(details)`).
3. **Handling the failure:** The route handler catches `ValidationError` (or inspects the returned error dict).
4. **Returning an HTTP error response:** Sending `400 Bad Request` with `details`.

Validation is for **expected** bad client input—don't wait for a database `NOT NULL` constraint to crash with `sqlite3.IntegrityError` when a simple check at the boundary can tell the client exactly which field was wrong.

---

## Where This Shows Up

In `examples/01-handling-invalid-input/main.py`, validation catches bad fields upfront before any database work runs.

---

## Try It

Explain why checking `title.strip()` before `INSERT INTO tasks` produces a better error than letting SQLite reject `NULL`.

---

## What You Need to Understand

- Input validation checks client data at the boundary; exception handling manages runtime failures.
- Validating upfront gives clients clear field-level feedback instead of generic database errors.

---

## Checkpoint

1. What is the difference between validating input and catching a database exception?
2. Why is it better to catch missing `title` during validation than during SQL execution?
