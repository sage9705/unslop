# Design Task 01: Identifying Responsibilities

*`00-foundations/10-application-architecture/design/01-identifying-responsibilities.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Before moving any code into new files, practice spotting mixed responsibilities in an existing handler:

```python
def do_POST(self):
    if self.path == "/tasks":
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))
        title = data.get("title", "").strip()
        if not title or len(title) > 200:
            body = json.dumps({"error": {"code": "VALIDATION_ERROR", "message": "Invalid title"}}).encode()
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        row = conn.execute("SELECT id FROM projects WHERE id = ?", (data.get("project_id"),)).fetchone()
        if row is None:
            ...
        cursor = conn.execute(
            "INSERT INTO tasks (project_id, title, completed, priority) VALUES (?, ?, 0, ?)",
            (data["project_id"], title, data.get("priority", "medium")),
        )
        conn.commit()
        body = json.dumps({"id": cursor.lastrowid, "title": title, "completed": False}).encode()
        self.send_response(201)
        ...
```

---

## Your Task

1. Label each block of lines in `do_POST` as one of:
   - HTTP communication (parsing request / sending response)
   - Input validation
   - Business rules (defaults, parent existence)
   - SQL / data access
   - Response formatting
2. Explain **why** keeping all five inside `do_POST` makes future changes risky (e.g., if you add a CLI importer or rename a database column).

---

## Next Step

Move to [`02-drawing-module-boundaries.md`](./02-drawing-module-boundaries.md).
