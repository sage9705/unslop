"""Small Task HTTP server factory for API testing."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


def make_handler(tasks, next_id_ref):
    class TaskApiHandler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass  # Silence server logs during test runs

        def _send_json(self, status, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/tasks":
                self._send_json(200, {"items": tasks})
                return
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})

        def do_POST(self):
            if self.path != "/tasks":
                self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
                return
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            title = data.get("title", "").strip()
            if not title:
                self._send_json(400, {"error": {"code": "VALIDATION_ERROR", "message": "Title is required."}})
                return
            task = {"id": next_id_ref[0], "title": title, "completed": False}
            next_id_ref[0] += 1
            tasks.append(task)
            self._send_json(201, task)

    return TaskApiHandler


def start_test_server():
    server = HTTPServer(("localhost", 0), make_handler([], [1]))
    return server
