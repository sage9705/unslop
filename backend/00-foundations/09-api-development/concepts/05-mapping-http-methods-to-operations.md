# Mapping HTTP Methods to Operations

*`00-foundations/09-api-development/concepts/05-mapping-http-methods-to-operations.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You know the HTTP methods from `08-http-deep-dive`. How do they map to real application operations?

---

## The Standard Mapping

| Method | API operation | Example |
|---|---|---|
| `GET` | Retrieve a resource or list of resources | `GET /tasks`, `GET /tasks/12` |
| `POST` | Create a resource or initiate an operation | `POST /tasks` |
| `PUT` | Replace a resource completely | `PUT /tasks/12` |
| `PATCH` | Partially update a resource | `PATCH /tasks/12` |
| `DELETE` | Remove a resource | `DELETE /tasks/12` |

---

## Why Not Use `POST` for Everything?

Some beginners use `POST` for every endpoint because `POST` can carry a request body:

- `POST /getTasks`
- `POST /updateTask`
- `POST /deleteTask`

Using `POST` for everything throws away the meaning built into HTTP:

1. **Clarity:** `DELETE /tasks/12` immediately tells any developer or tool what the request does. `POST /tasks/12` is ambiguous.
2. **Safety & Caching:** `GET` requests are safe (they do not modify data) and can be cached. `POST` requests cannot.
3. **Browser and Tooling Support:** HTTP proxies, browsers, and client libraries treat `GET`, `PUT`, and `DELETE` differently from `POST`.

---

## `PUT` vs. `PATCH`

Both update a resource, but they mean different things:

- **`PUT /tasks/12`** replaces the **entire** task. If a task has `title`, `priority`, and `completed`, the client sends all of them. Any omitted optional field is reset or cleared.
- **`PATCH /tasks/12`** updates **only the fields provided**. If the client sends `{"completed": true}`, only `completed` changes; `title` and `priority` stay as they are.

In practice, `PATCH` is very common for partial updates like marking a task complete or changing its title.

---

## Status Codes Pair with Methods

Each method naturally pairs with specific status codes:

- `GET` → `200 OK` (or `404 Not Found`)
- `POST` → `201 Created` (or `400 Bad Request`)
- `PUT` / `PATCH` → `200 OK` (or `404 Not Found` / `400 Bad Request`)
- `DELETE` → `204 No Content` (or `200 OK`, or `404 Not Found`)

---

## Where This Shows Up

In `examples/02-crud-endpoints/`, you will see all of these methods handled on `/tasks` and `/tasks/<id>` in one Python server.

---

## Try It

Decide which HTTP method fits each operation:

1. Fetch details for project `8`
2. Change only the `title` of task `12`
3. Add a new comment to task `12`
4. Remove user `5`

---

## What You Need to Understand

- `GET` retrieves, `POST` creates, `PUT` replaces, `PATCH` partially updates, and `DELETE` removes.
- The HTTP method communicates the intended operation so the URL stays clean.
- `PUT` expects a full representation; `PATCH` expects only the fields to change.

---

## Checkpoint

1. What is the difference between `PUT /tasks/12` and `PATCH /tasks/12`?
2. Why is using `POST` for reading or deleting considered poor API design?
3. What status code does a successful `POST` creation usually return?
