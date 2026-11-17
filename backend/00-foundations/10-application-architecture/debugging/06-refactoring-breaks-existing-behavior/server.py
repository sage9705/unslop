"""Refactored server that accidentally changed status code and field type."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json


def create_task_service(title):
    # Regression 1: returns integer 0 instead of boolean False
    return {"id": 1, "title": title.strip(), "completed": 0}


class RegressedHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/tasks":
            self._send_json(404, {"error": "Not found"})
            return
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))
        task = create_task_service(data["title"])
        # Regression 2: returns 200 instead of 201
        self._send_json(200, task)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), RegressedHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
