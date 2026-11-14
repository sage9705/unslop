# Example 06: Dependency Management

*`00-foundations/10-application-architecture/examples/06-dependency-management/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Shows explicit, one-way dependency passing without global database variables: `main.py` creates the SQLite connection and passes it down through `routes.py` -> `services.py` -> `data_access.py`.

## Concepts It Demonstrates

- [`09-dependencies-and-dependency-direction.md`](../../concepts/09-dependencies-and-dependency-direction.md)
- [`11-coupling.md`](../../concepts/11-coupling.md)

## How to Run

From inside `06-dependency-management/`:

```bash
python -m src.main
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Explicit dependencies"}'
```
