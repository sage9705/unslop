# Modules and Packages

*`00-foundations/10-application-architecture/concepts/04-modules-and-packages.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How do Python files and folders turn separated functions into an organized codebase?

---

## Modules

In Python, any `.py` file is a **module**. If you have `tasks.py`, another file `main.py` can import from it:

```python
# main.py
from tasks import list_tasks, create_task
```

Splitting a 500-line `app.py` into `main.py`, `tasks.py`, and `projects.py` immediately gives each file a clear focus.

---

## Packages

A **package** is a directory containing Python modules (and optionally an `__init__.py` file):

```
src/
├── __init__.py
├── main.py
├── routes.py
├── services.py
└── db.py
```

Inside `src/main.py` or when running `python -m src.main`, imports use clear, explicit paths:

```python
from src.services import create_task
from src.db import insert_task
```

---

## Guidelines for Splitting Modules

- **Group related functions:** Put task logic in `tasks.py` or `services.py`, not in `helpers.py` or `utils.py` (which quickly become dumping grounds).
- **Avoid tiny one-function files:** You don't need 20 files for 20 functions. Split when a file has distinct responsibilities or grows hard to scan.
- **Keep import paths simple:** Shallow folders (`src/routes.py`, `src/services.py`) are much easier to navigate than deep nested trees.

---

## Where This Shows Up

In `examples/02-separated-modules/`, a single `app.py` is split into `main.py` (HTTP server) and `tasks.py` (task operations).

---

## Try It

Run `examples/02-separated-modules/main.py` and trace how `main.py` imports and calls functions from `tasks.py`.

---

## What You Need to Understand

- A Python module is a `.py` file; a package is a folder of modules.
- Modules let you group related functions and keep files focused.
- Avoid generic dumping-ground modules like `utils.py` or unnecessary deep folder nesting.

---

## Checkpoint

1. What is the difference between a Python module and a Python package?
2. Why is `tasks.py` usually a better module name than `misc_helpers.py`?
