# Exercise 07: Review Application Structure

*`00-foundations/10-application-architecture/exercises/07-review-application-structure/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Evaluate the following proposed structure for a 3-resource Python API (`users`, `projects`, `tasks`):

```
app/
├── abstract_base_repository.py
├── abstract_service_factory.py
├── utils.py  (contains SQLite connection, email regex, date formatting, and HTTP error helper)
├── handlers.py  (800 lines, contains all routes and raw SQL for projects)
└── task_service.py  (imports handlers.py for send_error)
```

## What You Need to Do

Write a short `review.md` identifying:
1. At least 4 structural problems (unnecessary abstractions, low cohesion in `utils.py`, SQL in `handlers.py`, upward dependency in `task_service.py`).
2. A simpler, clearer structure that fixes every issue without introducing enterprise boilerplate.
3. The dependency direction of your improved structure.

## Concepts You'll Need

All concepts from `01-why-application-structure-matters.md` through `13-refactoring-existing-code.md`.
