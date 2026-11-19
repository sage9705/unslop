# Integration Testing

*`00-foundations/11-testing/concepts/07-integration-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If your individual functions pass their unit tests, how do you know they actually work together with your database?

---

## Testing Component Boundaries

A function might pass unit tests on its own, yet fail when connected to another module or SQLite:
- A SQL query might reference a misspelled column name.
- A foreign-key constraint might reject an insert.
- A service might pass a string where the data-access layer expects an integer.

**Integration testing** verifies that multiple components work together correctly:

```
Task Service
     |
     v
Data Access Module
     |
     v
SQLite Database
```

---

## Testing Against a Real Temporary Database

For SQLite integration tests, use a temporary database (`:memory:` or `tempfile.TemporaryDirectory()`) rather than mocking SQLite:
- You test real SQL queries, real constraints (`PRAGMA foreign_keys = ON`), and real row serialization.
- Your development/production database file is never touched.

---

## Where This Shows Up

In `examples/04-testing-database-operations/test_database.py`, tests create a fresh `:memory:` SQLite database, run real `insert_task` and `fetch_task` calls, and verify foreign-key constraints.

---

## Try It

Run `python -m unittest` in `examples/04-testing-database-operations/`.

---

## What You Need to Understand

- Integration tests verify that multiple modules (like services + data access + SQLite) work together.
- Use a fresh temporary or `:memory:` SQLite database so tests are real and safe.

---

## Checkpoint

1. What kinds of bugs can integration tests catch that unit tests miss?
2. Why should database integration tests use a temporary database instead of your main `app.db`?
