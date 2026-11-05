"""Minimal resource-oriented HTTP API exposing /tasks and /tasks/<id>."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

TASKS = [
    {"id": 1, "title": "Model API resources", "completed": True},
    {"id": 2, "title": "Design endpoint URLs", "completed": False},
    {"id": 3, "title": "Return JSON representations", "completed": False},
]


class SimpleResourceHandler(BaseHTTPRequestHandler):
    """Handle read-only requests for the tasks resource."""

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            self._send_json(200, {"items": TASKS})
            return

        if self.path.startswith("/tasks/"):
            raw_id = self.path[len("/tasks/"):]
            if not raw_id.isdigit():
                self._send_json(400, {"error": "Task ID must be an integer."})
                return

            task_id = int(raw_id)
            task = next((t for t in TASKS if t["id"] == task_id), None)
            if task is None:
                self._send_json(404, {"error": f"Task {task_id} not found."})
                return

            self._send_json(200, task)
            return

        self._send_json(404, {"error": "Endpoint not found."})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), SimpleResourceHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
