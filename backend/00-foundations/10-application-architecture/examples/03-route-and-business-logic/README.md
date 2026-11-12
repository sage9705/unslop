# Example 03: Route and Business Logic

*`00-foundations/10-application-architecture/examples/03-route-and-business-logic/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Organizes the code into a `src/` package with dedicated `routes.py` (HTTP translation) and `services.py` (business rules), booted by `main.py`.

## Concepts It Demonstrates

- [`05-route-handlers-and-controllers.md`](../../concepts/05-route-handlers-and-controllers.md)
- [`06-business-logic.md`](../../concepts/06-business-logic.md)

## How to Run

From inside `03-route-and-business-logic/`:

```bash
python -m src.main
```

```bash
curl http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Clean routes"}'
curl -i -X PATCH http://localhost:8000/tasks/1 -H "Content-Type: application/json" -d '{"completed":true}'
```
