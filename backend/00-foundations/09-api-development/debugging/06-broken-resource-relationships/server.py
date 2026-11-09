"""Broken server that allows orphan tasks and ignores missing parent projects."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
# Bug: PRAGMA foreign_keys = ON is missing (SQLite defaults to OFF)
conn.execute("CREATE TABLE projects (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
conn.execute(
    """
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY,
        project_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        FOREIGN KEY (project_id) REFERENCES projects(id)
    )
    """
)
conn.execute("INSERT INTO projects (name) VALUES ('Website Redesign')")
conn.commit()


class BrokenRelationshipHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parts = [p for p in self.path.strip("/").split("/") if p]
        if len(parts) == 3 and parts[0] == "projects" and parts[2] == "tasks" and parts[1].isdigit():
            project_id = int(parts[1])
            rows = conn.execute(
                "SELECT id, project_id, title FROM tasks WHERE project_id = ?",
                (project_id,),
            ).fetchall()
            self._send_json(200, {"items": [dict(r) for r in rows]})
            return
        self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        parts = [p for p in self.path.strip("/").split("/") if p]
        if len(parts) == 3 and parts[0] == "projects" and parts[2] == "tasks" and parts[1].isdigit():
            project_id = int(parts[1])
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            cursor = conn.execute(
                "INSERT INTO tasks (project_id, title) VALUES (?, ?)",
                (project_id, data["title"]),
            )
            conn.commit()
            self._send_json(
                201, {"id": cursor.lastrowid, "project_id": project_id, "title": data["title"]}
            )
            return
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), BrokenRelationshipHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
