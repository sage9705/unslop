"""Broken server that turns unexpected SQL errors into 404 Not Found."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row


def get_task_from_db(task_id):
    try:
        # Bug: 'tasks' table was never created -> OperationalError!
        row = conn.execute("SELECT id, title FROM tasks WHERE id = ?", (task_id,)).fetchone()
        return dict(row) if row else None
    except Exception:
        # Bug: masks database crash as "not found"
        return None


class MisleadingErrorHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks/1":
            task = get_task_from_db(1)
            if task is None:
                self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Task not found."}})
                return
            self._send_json(200, task)
            return
        self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Endpoint not found."}})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), MisleadingErrorHandler).serve_forever()
