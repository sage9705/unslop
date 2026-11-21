# Organizing a Test Suite

*`00-foundations/11-testing/concepts/15-organizing-a-test-suite.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

As you add unit, integration, and API tests to a project, where should those test files live?

---

## Mirroring Purpose in `tests/`

Keep tests separate from `src/` in a top-level `tests/` directory grouped by what they test:

```
project/
│
├── src/
│   ├── tasks.py
│   └── users.py
│
└── tests/
    ├── unit/
    │   ├── test_tasks.py
    │   └── test_users.py
    │
    ├── integration/
    │   └── test_database.py
    │
    └── api/
        └── test_tasks_api.py
```

- **`tests/unit/`:** Fast, isolated function and validation tests.
- **`tests/integration/`:** Database queries and multi-module interactions.
- **`tests/api/`:** Full HTTP request/response contract tests.

Naming every test file `test_*.py` allows `python -m unittest discover -s tests` to find and run everything automatically.

---

## Where This Shows Up

In `projects/01-test-task-management-api/`, you will organize your Task Management API test suite into `unit/`, `integration/`, and `api/` folders.

---

## Try It

Look at `tools/03-test-discovery.md` to see how `unittest discover` locates `test_*.py` files inside nested `tests/` folders.

---

## What You Need to Understand

- Group tests in `tests/` by scope (`unit/`, `integration/`, `api/`).
- Name files `test_*.py` (and include `__init__.py` if using packages) so test discovery finds them automatically.

---

## Checkpoint

1. Why is it helpful to separate `unit/`, `integration/`, and `api/` tests?
2. What naming convention lets `unittest discover` find your test files automatically?
