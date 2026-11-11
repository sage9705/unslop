# Coupling

*`00-foundations/10-application-architecture/concepts/11-coupling.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Why does changing one small thing in a codebase sometimes force you to edit five other files?

---

## What Coupling Means

**Coupling** measures how strongly different modules or components depend on each other's internal details.

- **Tight coupling (fragile):** Five different route handlers directly access `conn.execute("SELECT id, title, is_done FROM tasks ...")` and unpack tuple indexes `row[2]`. If you rename `is_done` to `completed`, all five route handlers break.
- **Loose coupling (resilient):** Route handlers call `services.get_task(task_id)` and receive a clean dictionary `{"id": ..., "title": ..., "completed": ...}`. Changing the SQLite column name only requires updating `data_access.py`.

---

## How Boundaries Reduce Unnecessary Coupling

Some coupling is normal—`routes.py` *must* know what functions `services.py` provides. The goal is to avoid **unnecessary** coupling to internal details:

- Hide SQL table/column details behind `data_access.py`.
- Hide HTTP header/status details inside `routes.py`.
- Pass plain Python data (dicts, strings, ints) between layers rather than passing raw `BaseHTTPRequestHandler` or `sqlite3.Cursor` objects everywhere.

---

## Where This Shows Up

In `examples/06-dependency-management/`, passing a clean dictionary contract between `data_access.py`, `services.py`, and `routes.py` lets you change SQLite storage without touching routes.

---

## Try It

Suppose `services.py` receives `handler` (`BaseHTTPRequestHandler`) as an argument. What is it tightly coupled to, and what happens if you try to call that service from a CLI script?

---

## What You Need to Understand

- Coupling is how much one module depends on the internal details of another.
- Tight coupling makes small changes ripple across many files.
- Clean boundaries and plain data interfaces keep coupling low.

---

## Checkpoint

1. What is the difference between cohesion (within a module) and coupling (between modules)?
2. Give an example of tight coupling between a route handler and a database table.
