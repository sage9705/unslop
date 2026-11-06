"""Projects and Tasks related resources with SQLite foreign keys."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3


def init_db():
    """Initialize SQLite with foreign keys enabled and seed projects/tasks."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute(
        """
        CREATE TABLE projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (project_id) REFERENCES projects(id)
        )
        """
    )
    conn.execute("INSERT INTO projects (name) VALUES (?)", ("Website Redesign",))
    conn.execute("INSERT INTO projects (name) VALUES (?)", ("Mobile App",))
    conn.execute(
        "INSERT INTO tasks (project_id, title, completed) VALUES (?, ?, ?)",
        (1, "Design homepage", 1),
    )
    conn.execute(
        "INSERT INTO tasks (project_id, title, completed) VALUES (?, ?, ?)",
        (1, "Build API", 0),
    )
    conn.commit()
    return conn


DB = init_db()


class RelatedResourceHandler(BaseHTTPRequestHandler):
    """Serve /projects, /projects/<id>/tasks, and /tasks/<id>."""

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, status_code, code, message):
        self._send_json(status_code, {"error": {"code": code, "message": message}})

    def _project_exists(self, project_id):
        row = DB.execute("SELECT id FROM projects WHERE id = ?", (project_id,)).fetchone()
        return row is not None

    def do_GET(self):
        parts = [p for p in self.path.strip("/").split("/") if p]

        if parts == ["projects"]:
            rows = DB.execute("SELECT id, name FROM projects ORDER BY id").fetchall()
            self._send_json(200, {"items": [dict(r) for r in rows]})
            return

        if len(parts) == 3 and parts[0] == "projects" and parts[2] == "tasks" and parts[1].isdigit():
            project_id = int(parts[1])
            if not self._project_exists(project_id):
                self._send_error(404, "NOT_FOUND", f"Project {project_id} not found.")
                return
            rows = DB.execute(
                "SELECT id, project_id, title, completed FROM tasks WHERE project_id = ? ORDER BY id",
                (project_id,),
            ).fetchall()
            items = [
                {
                    "id": r["id"],
                    "project_id": r["project_id"],
                    "title": r["title"],
                    "completed": bool(r["completed"]),
                }
                for r in rows
            ]
            self._send_json(200, {"items": items})
            return

        if len(parts) == 2 and parts[0] == "tasks" and parts[1].isdigit():
            task_id = int(parts[1])
            row = DB.execute(
                "SELECT id, project_id, title, completed FROM tasks WHERE id = ?",
                (task_id,),
            ).fetchone()
            if row is None:
                self._send_error(404, "NOT_FOUND", f"Task {task_id} not found.")
                return
            self._send_json(
                200,
                {
                    "id": row["id"],
                    "project_id": row["project_id"],
                    "title": row["title"],
                    "completed": bool(row["completed"]),
                },
            )
            return

        self._send_error(404, "NOT_FOUND", "Endpoint not found.")

    def do_POST(self):
        parts = [p for p in self.path.strip("/").split("/") if p]
        if len(parts) == 3 and parts[0] == "projects" and parts[2] == "tasks" and parts[1].isdigit():
            project_id = int(parts[1])
            if not self._project_exists(project_id):
                self._send_error(404, "NOT_FOUND", f"Project {project_id} not found.")
                return

            length = int(self.headers.get("Content-Length", 0))
            try:
                data = json.loads(self.rfile.read(length).decode("utf-8"))
            except (UnicodeDecodeError, json.JSONDecodeError):
                self._send_error(400, "INVALID_JSON", "Request body must be valid JSON.")
                return

            title = data.get("title") if isinstance(data, dict) else None
            if not isinstance(title, str) or not title.strip():
                self._send_error(400, "VALIDATION_ERROR", "Task title is required.")
                return

            cursor = DB.execute(
                "INSERT INTO tasks (project_id, title, completed) VALUES (?, ?, ?)",
                (project_id, title.strip(), 0),
            )
            DB.commit()
            self._send_json(
                201,
                {
                    "id": cursor.lastrowid,
                    "project_id": project_id,
                    "title": title.strip(),
                    "completed": False,
                },
            )
            return

        self._send_error(404, "NOT_FOUND", "Endpoint not found.")


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), RelatedResourceHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
