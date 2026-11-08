"""Broken server with inconsistent endpoint naming across resources."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

USERS = [{"id": 1, "name": "Ada"}]
TASKS = [{"id": 1, "title": "Initial task", "completed": False}]
NEXT_TASK_ID = 2


class InconsistentHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/users":
            self._send_json(200, {"items": USERS})
        elif self.path == "/users/1":
            self._send_json(200, USERS[0])
        elif self.path == "/getTasks":
            self._send_json(200, {"items": TASKS})
        else:
            self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        global NEXT_TASK_ID
        if self.path == "/createNewTask":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            task = {"id": NEXT_TASK_ID, "title": data["title"], "completed": False}
            NEXT_TASK_ID += 1
            TASKS.append(task)
            self._send_json(201, task)
        elif self.path.startswith("/removeTask?id="):
            task_id = int(self.path.split("=")[1])
            TASKS[:] = [t for t in TASKS if t["id"] != task_id]
            self._send_json(200, {"deleted": True})
        else:
            self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), InconsistentHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
