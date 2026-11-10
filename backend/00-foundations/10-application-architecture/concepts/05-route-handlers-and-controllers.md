# Route Handlers and Controllers

*`00-foundations/10-application-architecture/concepts/05-route-handlers-and-controllers.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If business logic and SQL queries move out of the HTTP layer, what is left for a route handler to do?

---

## The Job of a Route Handler

A **route handler** (sometimes organized into **controllers** in web frameworks) is the translator between HTTP and your application.

Its responsibilities are strictly HTTP-focused:
1. **Receive** the incoming HTTP request (method, path, query params, body).
2. **Extract** and parse the input (e.g., `task_id` from `/tasks/12`, JSON from `rfile`).
3. **Call** the appropriate application logic function (e.g., `services.update_task(task_id, data)`).
4. **Translate** the result or error into an HTTP response (status code `200`/`201`/`400`/`404`, headers, JSON body).

```python
def handle_create_task(self):
    data, err = self._read_json()
    if err:
        return self._send_error(400, "INVALID_JSON", err)

    task, error = services.create_task(data)
    if error:
        return self._send_error(error["status"], error["code"], error["message"], error.get("details"))

    self._send_json(201, task, headers={"Location": f"/tasks/{task['id']}"})
```

Notice how short and readable that handler is! It contains zero SQL and zero business rules about task priorities.

---

## Controllers as an Organizational Idea

When you have many routes (`/users`, `/projects`, `/tasks`), you can group handlers by resource (`routes/users.py`, `routes/projects.py`, `routes/tasks.py`). Whether you call them route handlers or controllers, the principle is the same: **keep them thin** and focused on HTTP translation.

---

## Where This Shows Up

In `examples/03-route-and-business-logic/src/routes.py`, the handler only parses HTTP requests, calls `services.py`, and writes HTTP responses.

---

## Try It

Look at `exercises/06-refactor-a-route-handler/README.md` to see how a bloated 50-line handler shrinks to ~10 lines once business and database logic are extracted.

---

## What You Need to Understand

- Route handlers translate between HTTP and application logic.
- A handler extracts input, calls a service/application function, and formats the HTTP response.
- Handlers should be thin: no raw SQL and no complex business rules inside them.

---

## Checkpoint

1. What are the four responsibilities of a route handler?
2. Why is a "thin handler" easier to read and maintain than one containing SQL and validation rules?
