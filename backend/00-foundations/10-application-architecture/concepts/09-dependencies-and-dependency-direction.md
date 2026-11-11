# Dependencies and Dependency Direction

*`00-foundations/10-application-architecture/concepts/09-dependencies-and-dependency-direction.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Which modules should import which other modules—and what goes wrong when everything imports everything?

---

## What a Dependency Is

Module A **depends on** Module B when Module A imports or calls Module B.

In a well-structured layered application, dependencies flow in **one direction** (top to bottom):

```
routes.py  ──>  services.py  ──>  data_access.py
```

- `routes.py` imports `services.py`.
- `services.py` imports `data_access.py`.
- `data_access.py` imports `sqlite3` (never `services.py` or `routes.py`!).

---

## Why Dependency Direction Matters

Look what happens if `data_access.py` imports `routes.py` or `services.py` imports `routes.py`:

1. **Circular imports:** `routes.py` imports `services.py`, and `services.py` imports `routes.py`. Python raises `ImportError: cannot import name ... from partially initialized module`.
2. **Tangled responsibilities:** Your database layer now depends on HTTP concepts!
3. **Harder changes:** You cannot change a route handler without worrying that a database helper depends on it.

Keep dependencies **acyclic** (no loops) and pointing **downward** toward data access.

---

## Where This Shows Up

In `debugging/01-circular-imports/`, two modules import each other and crash on startup. Breaking the cycle by fixing dependency direction solves it cleanly.

---

## Try It

Draw the import arrows for `examples/05-layered-application/src/`. Confirm there are no arrows pointing upward or forming a circle.

---

## What You Need to Understand

- A dependency exists whenever one module imports or relies on another.
- Dependencies should flow in one direction: HTTP interface → application logic → data access.
- Lower layers (`data_access.py`) must never import higher layers (`routes.py`).
- Circular imports are a symptom of unclear boundaries.

---

## Checkpoint

1. In a layered application, which direction should imports point?
2. Why does a circular import happen in Python, and what architectural problem does it reveal?
