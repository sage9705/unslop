"""Thin HTTP route handlers delegating to services."""

from http.server import BaseHTTPRequestHandler
import json
from src import services


class TaskRouteHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        try:
            return json.loads(self.rfile.read(length).decode("utf-8")), None
        except (UnicodeDecodeError, json.JSONDecodeError):
            return None, "Request body must be valid JSON."

    def do_GET(self):
        if self.path == "/tasks":
            self._send_json(200, {"items": services.list_tasks()})
            return
        self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})

    def do_POST(self):
        if self.path != "/tasks":
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
            return

        data, err = self._read_json()
        if err:
            self._send_json(400, {"error": {"code": "INVALID_JSON", "message": err}})
            return

        task, error = services.create_task(data)
        if error:
            self._send_json(error["status"], {"error": {"code": error["code"], "message": error["message"]}})
            return
        self._send_json(201, task)

    def do_PATCH(self):
        if not self.path.startswith("/tasks/"):
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
            return

        raw_id = self.path[len("/tasks/"):]
        if not raw_id.isdigit():
            self._send_json(400, {"error": {"code": "INVALID_ID", "message": "Task ID must be an integer."}})
            return

        data, err = self._read_json()
        if err:
            self._send_json(400, {"error": {"code": "INVALID_JSON", "message": err}})
            return

        task, error = services.update_task(int(raw_id), data)
        if error:
            self._send_json(error["status"], {"error": {"code": error["code"], "message": error["message"]}})
            return
        self._send_json(200, task)
