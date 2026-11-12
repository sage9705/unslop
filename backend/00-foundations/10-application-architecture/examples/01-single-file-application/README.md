# Example 01: Single-File Application

*`00-foundations/10-application-architecture/examples/01-single-file-application/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

The starting point: a working Task API where HTTP handling, validation, business rules, and SQLite queries all live inside `app.py`.

## Concepts It Demonstrates

- [`01-why-application-structure-matters.md`](../../concepts/01-why-application-structure-matters.md)
- [`02-responsibilities-and-boundaries.md`](../../concepts/02-responsibilities-and-boundaries.md)

## How to Run

```bash
python app.py
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Refactor me"}'
```

## Notice

Read `app.py` and observe how `do_POST` mixes JSON parsing, validation, default values, SQL `INSERT`, and HTTP response headers in one method. The next examples split these apart step by step.
