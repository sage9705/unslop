"""Broken server that accepts invalid task data and crashes on bad JSON."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

TASKS = []
NEXT_ID = 1


class UnvalidatedHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks":
            self._send_json(200, {"items": TASKS})
            return
        self._send_json(404, {"error": "Not found"})

    def do_POST(self):
        global NEXT_ID
        if self.path != "/tasks":
            self._send_json(404, {"error": "Not found"})
            return

        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))

        task = {
            "id": NEXT_ID,
            "title": data.get("title", ""),
            "priority": data.get("priority", "medium"),
            "completed": data.get("completed", False),
        }
        NEXT_ID += 1
        TASKS.append(task)
        self._send_json(201, task)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), UnvalidatedHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
