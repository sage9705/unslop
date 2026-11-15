# Exercise 01: Identify Mixed Responsibilities

*`00-foundations/10-application-architecture/exercises/01-identify-mixed-responsibilities/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Open `examples/01-single-file-application/app.py`. It works, but HTTP handling, validation, business rules, and SQLite queries are mixed together.

## What You Need to Do

1. Read `app.py` line by line and annotate every block with its responsibility (`HTTP`, `Validation`, `Business Rule`, `Data Access`, `Response Formatting`).
2. List two changes that would be annoying or risky in the current single-file layout (for example: adding a `PATCH /tasks/<id>` route or reusing task creation from a CLI script).
3. Write down which responsibilities should move together and which should be separated.

## Concepts You'll Need

- [`01-why-application-structure-matters.md`](../../concepts/01-why-application-structure-matters.md)
- [`02-responsibilities-and-boundaries.md`](../../concepts/02-responsibilities-and-boundaries.md)
