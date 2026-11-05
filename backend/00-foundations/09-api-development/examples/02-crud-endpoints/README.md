# Example 02: CRUD Endpoints

*`00-foundations/09-api-development/examples/02-crud-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Implements full CRUD (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`) on `/tasks` and `/tasks/<id>` using HTTP methods to express operations.

## Concepts It Demonstrates

- [`05-mapping-http-methods-to-operations.md`](../../concepts/05-mapping-http-methods-to-operations.md)
- [`06-designing-api-endpoints.md`](../../concepts/06-designing-api-endpoints.md)

## How to Run

```bash
python server.py
```

Then test each method:

```bash
curl -i http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Write tests"}'
curl -i -X PATCH http://localhost:8000/tasks/1 -H "Content-Type: application/json" -d '{"completed":true}'
curl -i -X PUT http://localhost:8000/tasks/1 -H "Content-Type: application/json" -d '{"title":"Updated title","completed":false}'
curl -i -X DELETE http://localhost:8000/tasks/1
```

## Sample Output

- `GET /tasks` → `200 OK`
- `POST /tasks` → `201 Created` with `Location: /tasks/<id>`
- `PATCH /tasks/1` → `200 OK` (updates only provided fields)
- `PUT /tasks/1` → `200 OK` (replaces full resource)
- `DELETE /tasks/1` → `204 No Content` (empty body)

## Try Changing

- Send `DELETE /tasks/1` twice and observe `204` then `404`.
- Send `PATCH` with only `{"title": "New"}` and notice `completed` stays unchanged.
