# Error Handling Boundaries

*`00-foundations/12-error-handling-reliability/concepts/07-error-handling-boundaries.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

In a layered application, which layer should catch which errors?

---

## Responsibility per Layer

| Component | Responsibility |
|---|---|
| **Validation** | Identify invalid input fields and types |
| **Business logic** | Enforce domain rules and raise/return domain errors (`NotFoundError`, `ConflictError`) |
| **Data access** | Roll back failed transactions and propagate or translate DB errors |
| **Route handler** | Translate application outcomes/exceptions into HTTP status codes and JSON |
| **Logging** | Record diagnostic context for unexpected failures |

Every function should **not** independently format HTTP JSON responses. Keeping HTTP translation at the route-handler boundary means your business logic works identically from HTTP, CLI, or tests.

---

## Where This Shows Up

In `examples/04-consistent-api-errors/server.py`, domain exceptions (`NotFoundError`, `ConflictError`) are caught at the route boundary and mapped to `404` and `409`.

---

## Try It

If `data_access.py` returned `{"status": 404, ...}`, which boundary rule would that violate?

---

## What You Need to Understand

- Each layer handles the errors it understands and lets others propagate to the right boundary.
- Only the HTTP route boundary should translate errors into HTTP status codes and JSON.

---

## Checkpoint

1. Which layer should translate a `NotFoundError` into HTTP `404`?
2. Why shouldn't `data_access.py` construct HTTP JSON error bodies?
