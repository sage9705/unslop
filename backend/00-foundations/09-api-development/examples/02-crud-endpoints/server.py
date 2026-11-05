"""CRUD endpoints on /tasks and /tasks/<id> using standard HTTP methods."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

TASKS = [
    {"id": 1, "title": "Learn HTTP methods", "completed": False},
]
NEXT_ID = 2


class CrudTaskHandler(BaseHTTPRequestHandler):
    """Handle GET, POST, PUT, PATCH, and DELETE for /tasks."""

    def _send_json(self, status_code, payload, headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if headers:
            for key, value in headers.items():
                self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def _send_empty(self, status_code):
        self.send_response(status_code)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def _parse_task_id(self):
        if not self.path.startswith("/tasks/"):
            return None
        raw_id = self.path[len("/tasks/"):]
        return int(raw_id) if raw_id.isdigit() else None

    def _find_task(self, task_id):
        return next((t for t in TASKS if t["id"] == task_id), None)

    def do_GET(self):
        if self.path == "/tasks":
            self._send_json(200, {"items": TASKS})
            return

        task_id = self._parse_task_id()
        if task_id is None:
            self._send_json(404, {"error": "Not found"})
            return

        task = self._find_task(task_id)
        if task is None:
            self._send_json(404, {"error": "Task not found"})
            return
        self._send_json(200, task)

    def do_POST(self):
        global NEXT_ID
        if self.path != "/tasks":
            self._send_json(404, {"error": "Not found"})
            return

        data = self._read_json()
        task = {
            "id": NEXT_ID,
            "title": data["title"],
            "completed": bool(data.get("completed", False)),
        }
        NEXT_ID += 1
        TASKS.append(task)
        self._send_json(201, task, headers={"Location": f"/tasks/{task['id']}"})

    def do_PUT(self):
        task_id = self._parse_task_id()
        task = self._find_task(task_id) if task_id is not None else None
        if task is None:
            self._send_json(404, {"error": "Task not found"})
            return

        data = self._read_json()
        task["title"] = data["title"]
        task["completed"] = bool(data.get("completed", False))
        self._send_json(200, task)

    def do_PATCH(self):
        task_id = self._parse_task_id()
        task = self._find_task(task_id) if task_id is not None else None
        if task is None:
            self._send_json(404, {"error": "Task not found"})
            return

        data = self._read_json()
        if "title" in data:
            task["title"] = data["title"]
        if "completed" in data:
            task["completed"] = bool(data["completed"])
        self._send_json(200, task)

    def do_DELETE(self):
        task_id = self._parse_task_id()
        task = self._find_task(task_id) if task_id is not None else None
        if task is None:
            self._send_json(404, {"error": "Task not found"})
            return

        TASKS.remove(task)
        self._send_empty(204)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), CrudTaskHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
