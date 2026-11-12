"""Single-file Task API mixing HTTP, validation, business rules, and SQLite."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    """
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        priority TEXT NOT NULL DEFAULT 'medium',
        completed INTEGER NOT NULL DEFAULT 0
    )
    """
)
conn.execute("INSERT INTO tasks (title, priority, completed) VALUES ('Initial task', 'medium', 0)")
conn.commit()


class SingleFileTaskHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            rows = conn.execute("SELECT id, title, priority, completed FROM tasks ORDER BY id").fetchall()
            items = [
                {
                    "id": r["id"],
                    "title": r["title"],
                    "priority": r["priority"],
                    "completed": bool(r["completed"]),
                }
                for r in rows
            ]
            self._send_json(200, {"items": items})
            return
        self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})

    def do_POST(self):
        if self.path != "/tasks":
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
            return

        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"error": {"code": "INVALID_JSON", "message": "Invalid JSON."}})
            return

        title = data.get("title") if isinstance(data, dict) else None
        if not isinstance(title, str) or not title.strip():
            self._send_json(400, {"error": {"code": "VALIDATION_ERROR", "message": "Title is required."}})
            return

        priority = data.get("priority", "medium")
        if priority not in {"low", "medium", "high"}:
            self._send_json(400, {"error": {"code": "VALIDATION_ERROR", "message": "Invalid priority."}})
            return

        cursor = conn.execute(
            "INSERT INTO tasks (title, priority, completed) VALUES (?, ?, 0)",
            (title.strip(), priority),
        )
        conn.commit()
        self._send_json(
            201,
            {"id": cursor.lastrowid, "title": title.strip(), "priority": priority, "completed": False},
        )


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SingleFileTaskHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
