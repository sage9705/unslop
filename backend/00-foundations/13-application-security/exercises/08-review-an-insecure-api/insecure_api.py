"""Intentionally insecure local API for security review exercise."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3
import traceback

ADMIN_SECRET = "hardcoded-secret-token-999"

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, password TEXT)")
conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, owner_id INTEGER, title TEXT)")
conn.execute("INSERT INTO users VALUES (1, 'ada@example.com', 'plain-text-pw')")
conn.execute("INSERT INTO tasks VALUES (1, 1, 'Private Ada task')")
conn.commit()


class InsecureHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        try:
            if self.path.startswith("/users?email="):
                email = self.path.split("=", 1)[1]
                row = conn.execute(f"SELECT * FROM users WHERE email = '{email}'").fetchone()
                self._send_json(200, dict(row) if row else {})
                return

            if self.path.startswith("/tasks/"):
                task_id = int(self.path.split("/")[-1])
                row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
                self._send_json(200, dict(row) if row else {})
                return

            self._send_json(404, {"error": "Not found"})
        except Exception:
            self._send_json(500, {"trace": traceback.format_exc()})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), InsecureHandler).serve_forever()
