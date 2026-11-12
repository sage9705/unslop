# Example 02: Separated Modules

*`00-foundations/10-application-architecture/examples/02-separated-modules/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

First refactoring step from `01-single-file-application`: task operations move into `tasks.py`, leaving `main.py` focused on HTTP request/response handling. External behavior stays identical.

## Concepts It Demonstrates

- [`03-separation-of-concerns.md`](../../concepts/03-separation-of-concerns.md)
- [`04-modules-and-packages.md`](../../concepts/04-modules-and-packages.md)

## How to Run

```bash
python main.py
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Separated module"}'
```
