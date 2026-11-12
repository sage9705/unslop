"""HTTP entrypoint delegating task operations to tasks.py."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

import tasks


class TaskHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            self._send_json(200, {"items": tasks.list_tasks()})
            return
        self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})

    def do_POST(self):
        if self.path != "/tasks":
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
            return

        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"error": {"code": "INVALID_JSON", "message": "Invalid JSON."}})
            return

        created, error = tasks.create_task(data)
        if error:
            self._send_json(400, {"error": {"code": "VALIDATION_ERROR", "message": error}})
            return
        self._send_json(201, created)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), TaskHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
