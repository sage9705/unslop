# Design Task 04: Tracing Dependencies

*`00-foundations/10-application-architecture/design/04-tracing-dependencies.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Look at this proposed import graph for a layered application:

- `main.py` imports `routes` and `data_access` (to initialize the DB).
- `routes.py` imports `services` and `validation`.
- `services.py` imports `data_access` and `routes` (to reuse a JSON error helper).
- `data_access.py` imports `sqlite3`.

---

## Your Task

1. Draw the import arrows (`A -> B` means A imports B).
2. Spot the **circular dependency** in the list above.
3. Explain why `services.py` importing `routes.py` is a boundary violation as well as a circular import risk.
4. Propose a clean fix (e.g., returning domain errors from `services.py` and letting `routes.py` format HTTP responses, or placing shared error types in a small `errors.py` module).

---

## Next Step

Move to [`05-refactoring-without-changing-behavior.md`](./05-refactoring-without-changing-behavior.md).
