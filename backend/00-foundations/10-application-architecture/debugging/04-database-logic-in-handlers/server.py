"""Route handler with raw SQL queries embedded directly in HTTP methods."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, completed INTEGER NOT NULL DEFAULT 0)")
conn.execute("INSERT INTO tasks (title, completed) VALUES ('Initial', 0)")
conn.commit()


class SqlInHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            # Raw SQL in handler referencing old column name 'is_done'
            rows = conn.execute("SELECT id, title, is_done FROM tasks ORDER BY id").fetchall()
            items = [{"id": r["id"], "title": r["title"], "completed": bool(r["is_done"])} for r in rows]
            self._send_json(200, {"items": items})
            return
        self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        if self.path == "/tasks":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            cursor = conn.execute("INSERT INTO tasks (title, completed) VALUES (?, 0)", (data["title"],))
            conn.commit()
            self._send_json(201, {"id": cursor.lastrowid, "title": data["title"], "completed": False})
            return
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SqlInHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
