# Example 05: Layered Application

*`00-foundations/10-application-architecture/examples/05-layered-application/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A complete, clean layered Task API with `routes.py` (HTTP), `validation.py` (input checks), `services.py` (business rules), and `data_access.py` (SQLite), demonstrating the full request lifecycle.

## Concepts It Demonstrates

- [`08-application-layers.md`](../../concepts/08-application-layers.md)
- [`12-the-request-lifecycle.md`](../../concepts/12-the-request-lifecycle.md)

## How to Run

From inside `05-layered-application/`:

```bash
python -m src.main
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Layered task","priority":"high"}'
curl -i -X PATCH http://localhost:8000/tasks/1 -H "Content-Type: application/json" -d '{"completed":true}'
```
