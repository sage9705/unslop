"""Server with duplicated, drifted task validation across two endpoints."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

TASKS = []
NEXT_ID = 1


class DuplicatedLogicHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        global NEXT_ID
        length = int(self.headers.get("Content-Length", 0))
        data = json.loads(self.rfile.read(length).decode("utf-8"))

        if self.path == "/tasks":
            title = data.get("title", "").strip()
            priority = data.get("priority", "medium")
            if not title or priority not in {"low", "medium", "high"}:
                self._send_json(400, {"error": "Invalid task data."})
                return
            task = {"id": NEXT_ID, "project_id": None, "title": title, "priority": priority}
            NEXT_ID += 1
            TASKS.append(task)
            self._send_json(201, task)
            return

        if self.path == "/projects/1/tasks":
            # Duplicated logic that drifted: no strip(), no priority check
            title = data.get("title", "")
            priority = data.get("priority", "medium")
            if not title:
                self._send_json(400, {"error": "Invalid task data."})
                return
            task = {"id": NEXT_ID, "project_id": 1, "title": title, "priority": priority}
            NEXT_ID += 1
            TASKS.append(task)
            self._send_json(201, task)
            return

        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), DuplicatedLogicHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
