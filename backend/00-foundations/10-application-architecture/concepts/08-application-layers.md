# Application Layers

*`00-foundations/10-application-architecture/concepts/08-application-layers.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do route handlers, business logic, and data access fit together into one clear structure?

---

## The Three-Layer Mental Model

Putting the previous three lessons together gives a simple, practical layered structure:

```
       HTTP INTERFACE
             |
             |
       APPLICATION LOGIC
             |
             |
          DATA ACCESS
             |
             |
          DATABASE
```

Each layer has one clear responsibility:
1. **HTTP Interface (`routes.py`):** Reads HTTP requests, calls application logic, formats HTTP responses and status codes.
2. **Application Logic (`services.py`):** Enforces validation and business rules, coordinates operations.
3. **Data Access (`data_access.py` / `db.py`):** Runs parameterized SQL queries and maps rows to plain dicts.
4. **Database (SQLite):** Persists the data.

---

## Layers Are for Clarity, Not Ceremony

A layered structure is a tool to manage complexity—not a rule forcing you to create dozens of folders, classes, or wrapper files when a small module works fine.

If a simple endpoint only needs a thin handler calling a service function that calls `db.get_task()`, keep it simple. Don't add extra pass-through layers that do nothing.

---

## Where This Shows Up

In `examples/05-layered-application/src/`, you can run a complete Task API organized into `routes.py`, `validation.py`, `services.py`, and `data_access.py`.

---

## Try It

Trace what happens in `examples/05-layered-application/src/` when `POST /tasks` is called: which file handles each step?

---

## What You Need to Understand

- A layered application separates HTTP Interface, Application Logic, and Data Access.
- Information flows cleanly down through the layers and results flow back up.
- Layers exist to manage complexity, not to create unnecessary boilerplate.

---

## Checkpoint

1. Name the three code layers above the database and what each one is responsible for.
2. When can extra layers become unhelpful rather than helpful?
