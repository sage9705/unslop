# Example 04: Data Access Separation

*`00-foundations/10-application-architecture/examples/04-data-access-separation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Moves SQLite connection setup and SQL queries into `src/db.py`, so `src/services.py` focuses purely on business rules and `src/routes.py` focuses purely on HTTP.

## Concepts It Demonstrates

- [`07-data-access.md`](../../concepts/07-data-access.md)
- [`08-application-layers.md`](../../concepts/08-application-layers.md)

## How to Run

From inside `04-data-access-separation/`:

```bash
python -m src.main
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Separate SQL"}'
```
