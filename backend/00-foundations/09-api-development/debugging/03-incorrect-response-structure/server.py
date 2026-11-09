"""Broken server with inconsistent response shapes and leaked internal fields."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    "CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT, password_hash TEXT)"
)
conn.execute(
    "CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, completed INTEGER, created_at TEXT)"
)
conn.execute(
    "INSERT INTO users VALUES (1, 'Ada', 'ada@example.com', 'pbkdf2:sha256:secret_hash')"
)
conn.execute(
    "INSERT INTO tasks VALUES (1, 'Fix response shape', 0, '2026-10-18T10:00:00Z')"
)
conn.commit()


class InconsistentResponseHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            rows = conn.execute("SELECT id, title, completed FROM tasks").fetchall()
            items = [
                {"taskId": r["id"], "taskTitle": r["title"], "done": r["completed"]}
                for r in rows
            ]
            self._send_json(200, items)
        elif self.path == "/tasks/1":
            row = conn.execute("SELECT * FROM tasks WHERE id = 1").fetchone()
            self._send_json(200, dict(row))
        elif self.path == "/users/1":
            row = conn.execute("SELECT * FROM users WHERE id = 1").fetchone()
            self._send_json(200, dict(row))
        else:
            self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), InconsistentResponseHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
