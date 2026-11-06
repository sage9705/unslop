"""Request validation at the API boundary for POST /tasks."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

ALLOWED_PRIORITIES = {"low", "medium", "high"}
TASKS = []
NEXT_ID = 1


def validate_create_task(data):
    """Validate task creation payload and return field errors dict."""
    errors = {}

    if not isinstance(data, dict):
        return {"_body": "Request body must be a JSON object."}

    title = data.get("title")
    if title is None:
        errors["title"] = "This field is required."
    elif not isinstance(title, str) or not title.strip():
        errors["title"] = "Must be a non-empty string."
    elif len(title.strip()) > 200:
        errors["title"] = "Must be at most 200 characters."

    if "priority" in data:
        if data["priority"] not in ALLOWED_PRIORITIES:
            errors["priority"] = "Must be one of: low, medium, high."

    if "completed" in data and not isinstance(data["completed"], bool):
        errors["completed"] = "Must be a boolean (true or false)."

    return errors


class ValidatedTaskHandler(BaseHTTPRequestHandler):
    """Handle /tasks with strict input validation."""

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
        self._send_json(404, {"error": "Endpoint not found."})

    def do_POST(self):
        global NEXT_ID
        if self.path != "/tasks":
            self._send_json(404, {"error": "Endpoint not found."})
            return

        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)

        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"error": "Malformed JSON body."})
            return

        errors = validate_create_task(data)
        if errors:
            self._send_json(400, {"error": "Validation failed.", "details": errors})
            return

        task = {
            "id": NEXT_ID,
            "title": data["title"].strip(),
            "priority": data.get("priority", "medium"),
            "completed": data.get("completed", False),
        }
        NEXT_ID += 1
        TASKS.append(task)
        self._send_json(201, task)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), ValidatedTaskHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
