"""Route handler receiving the DB connection via closure."""

from http.server import BaseHTTPRequestHandler
import json
from src import services


def make_handler(conn):
    class TaskRouteHandler(BaseHTTPRequestHandler):
        def _send_json(self, status_code, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status_code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/tasks":
                self._send_json(200, {"items": services.list_tasks(conn)})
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

            task, error = services.create_task(conn, data)
            if error:
                self._send_json(error["status"], {"error": {"code": error["code"], "message": error["message"]}})
                return
            self._send_json(201, task)

    return TaskRouteHandler
