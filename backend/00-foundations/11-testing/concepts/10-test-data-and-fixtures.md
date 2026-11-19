# Test Data and Fixtures

*`00-foundations/11-testing/concepts/10-test-data-and-fixtures.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When testing tasks that belong to projects owned by users, how do you prepare that data cleanly without repeating 20 lines of setup in every test?

---

## Predictable Test Data

To test `POST /projects/1/tasks`, you first need a user and a project:

```
Test User
    |
    v
Test Project
    |
    v
Test Task
```

A **fixture** is the fixed, predictable baseline state a test needs before it runs.

In `unittest`, you can prepare fixtures in:
- **`setUp()` / `tearDown()`:** Runs before and after *each* test method so every test gets a fresh copy.
- **Helper functions** like `create_sample_project(conn, name="Test Project")`: Keeps each test readable by hiding repetitive `INSERT` boilerplate while letting tests customize the fields they care about.

---

## Keep Fixtures Minimal

Only create the data the test actually needs. If a test checks `validate_title`, it doesn't need a user, a project, and 50 seeded tasks. Smaller fixtures make tests faster and easier to read.

---

## Where This Shows Up

In `examples/04-testing-database-operations/test_database.py`, `setUp()` initializes a fresh schema and seeds a test project for each test.

---

## Try It

Write a small helper function `make_task(title="Sample", priority="medium", completed=False)` and see how much cleaner it makes test setup.

---

## What You Need to Understand

- Fixtures provide predictable, isolated starting data for tests.
- `setUp()`/`tearDown()` and small factory helpers avoid copy-pasted setup code.
- Keep fixtures minimal so each test stays focused.

---

## Checkpoint

1. What is a test fixture?
2. Why is `setUp()` preferred over creating shared module-level test data?
