# Separation of Concerns

*`00-foundations/10-application-architecture/concepts/03-separation-of-concerns.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What does "separation of concerns" mean in ordinary Python code?

---

## One Job per Part

**Separation of concerns** means dividing a program so each part focuses on one clear concern instead of doing everything at once.

Look at a function that mixes concerns:

```python
def handle_create_task(handler):
    length = int(handler.headers.get("Content-Length", 0))
    data = json.loads(handler.rfile.read(length))
    if not data.get("title"):
        handler.send_response(400)
        ...
    conn.execute("INSERT INTO tasks (title) VALUES (?)", (data["title"],))
    conn.commit()
    handler.send_response(201)
    ...
```

A function that creates a task should not need to know how `BaseHTTPRequestHandler` reads `rfile` or constructs HTTP headers.

Compare that with separated concerns:
- The **HTTP handler** parses the request body and sends the HTTP response.
- The **task creation function** validates/applies task rules and calls data access.
- The **data-access function** runs the SQL `INSERT`.

---

## Practical Benefits

1. **Easier to read:** Each function is short and answers one question.
2. **Easier to modify:** You can swap SQLite queries without touching HTTP status-code logic.
3. **Easier to test:** You can call `create_task("Write tests")` directly in Python without spinning up an `HTTPServer`.

---

## Where This Shows Up

In `examples/03-route-and-business-logic/`, HTTP request/response code stays in `routes.py` while task rules move into `services.py`.

---

## Try It

Look at a function you wrote in `06-first-server` or `09-api-development`. Does it both read `self.rfile` and execute `conn.execute(...)`? Sketch how you would split it into two functions.

---

## What You Need to Understand

- Separation of concerns means keeping HTTP parsing, business rules, and SQL operations in separate functions/modules.
- A business function should not depend on HTTP request/response objects.
- Separated code is easier to understand, modify, and test.

---

## Checkpoint

1. Why shouldn't a `create_task` business function know about `self.wfile` or HTTP headers?
2. Give two practical benefits of separating HTTP handling from business logic.
