# Example 03: Testing Business Logic

*`00-foundations/11-testing/examples/03-testing-business-logic/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Tests task business rules (`create_task`, `complete_task`) independently of HTTP and SQLite, using an isolated `TaskStore` per test.

## How to Run

```bash
python -m unittest -v
```
