# Debugging 01: Inconsistent Endpoints

*`00-foundations/09-api-development/debugging/01-inconsistent-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Our API works, but clients keep guessing the wrong URLs and HTTP methods. Users are under `/users/1`, tasks are under `/getTasks`, and creating a task uses `/createNewTask`."

## Reproduce It

Start the broken server:

```bash
python server.py
```

Run these requests:

```bash
curl -i http://localhost:8000/users/1
curl -i http://localhost:8000/getTasks
curl -i -X POST http://localhost:8000/createNewTask -H "Content-Type: application/json" -d '{"title":"Fix routes"}'
```

Now try calling the resource-oriented endpoints a client expects:

```bash
curl -i http://localhost:8000/tasks
curl -i http://localhost:8000/tasks/1
```

## Expected Behavior

Both `users` and `tasks` should follow one uniform, resource-oriented convention:
- `GET /users`, `GET /users/<id>`
- `GET /tasks`, `GET /tasks/<id>`, `POST /tasks`, `DELETE /tasks/<id>`

## Investigate

1. List every route in `server.py` and compare `users` vs. `tasks`.
2. Notice which routes put verbs in the URL or use `POST` for deletion.
3. Redesign the routes in `server.py` so every resource follows the same pattern.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Replace `/getTasks`, `/createNewTask`, and `POST /removeTask?id=...` with `GET /tasks`, `POST /tasks`, `GET /tasks/<id>`, and `DELETE /tasks/<id>`.

</details>

## Self Check

```bash
curl -i http://localhost:8000/tasks
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":"Clean routes"}'
curl -i -X DELETE http://localhost:8000/tasks/1
```

Should return `200`, `201`, and `204`.
