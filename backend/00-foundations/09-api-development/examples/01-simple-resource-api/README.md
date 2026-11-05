# Example 01: Simple Resource API

*`00-foundations/09-api-development/examples/01-simple-resource-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A minimal resource-oriented HTTP server exposing a `/tasks` collection and `/tasks/<id>` individual resource using `GET`.

## Concepts It Demonstrates

- [`02-designing-api-resources.md`](../../concepts/02-designing-api-resources.md)
- [`03-resource-identifiers-and-urls.md`](../../concepts/03-resource-identifiers-and-urls.md)
- [`04-rest-and-resource-oriented-design.md`](../../concepts/04-rest-and-resource-oriented-design.md)

## How to Run

```bash
python server.py
```

Then in another terminal:

```bash
curl -i http://localhost:8000/tasks
curl -i http://localhost:8000/tasks/1
curl -i http://localhost:8000/tasks/999
```

## Sample Output

```
GET /tasks -> 200 OK with JSON list of tasks
GET /tasks/1 -> 200 OK with single task JSON object
GET /tasks/999 -> 404 Not Found
```

## Try Changing

- Add a second resource `/projects` and `/projects/<id>`.
- Notice how both resources follow the exact same URL pattern.
