# The Request Lifecycle

*`00-foundations/10-application-architecture/concepts/12-the-request-lifecycle.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When a client sends `POST /projects/1/tasks`, how does the request travel through a well-structured application from start to finish?

---

## Tracing a Request Through the Layers

```
       CLIENT REQUEST
              |
              v
        ROUTE HANDLER       (parse HTTP method/path/JSON)
              |
              v
       APPLICATION LOGIC    (validate rules, check project exists)
              |
              v
         DATA ACCESS        (run parameterized INSERT/SELECT)
              |
              v
          DATABASE          (SQLite stores row)
              |
              v
         DATA ACCESS        (map row to Python dict)
              |
              v
       APPLICATION LOGIC    (return created task or domain error)
              |
              v
        ROUTE HANDLER       (set status 201, headers, JSON body)
              |
              v
       CLIENT RESPONSE
```

Every component has one clear job:
- The **route handler** knows HTTP, not SQL.
- The **application logic** knows task/project rules, not HTTP headers.
- **Data access** knows SQLite queries, not HTTP status codes.

---

## Where This Shows Up

In `examples/05-layered-application/`, you can step through `routes.py` → `validation.py` → `services.py` → `data_access.py` and trace this exact flow.

---

## Try It

Trace the **error path** when a client sends `POST /projects/999/tasks` (where project `999` does not exist) through the diagram above. At which layer is the missing project detected, and which layer turns it into `404 Not Found`?

---

## What You Need to Understand

- A request flows downward from HTTP handler → application logic → data access → database, and the result flows back up.
- Errors detected in application logic (like a missing project) are returned cleanly to the route handler, which maps them to HTTP status codes.

---

## Checkpoint

1. Which layer converts a domain error ("project not found") into an HTTP `404` status code?
2. Why does data access return plain Python dicts/values rather than HTTP responses?
