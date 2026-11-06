"""Consistent JSON error envelope across all failure types."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json

USERS = []
NEXT_ID = 1


class ConsistentErrorHandler(BaseHTTPRequestHandler):
    """Handle /users with a uniform error response structure."""

    def _send_json(self, status_code, payload, headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if headers:
            for key, value in headers.items():
                self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, status_code, code, message, details=None, headers=None):
        error_obj = {"code": code, "message": message}
        if details:
            error_obj["details"] = details
        self._send_json(status_code, {"error": error_obj}, headers=headers)

    def do_GET(self):
        if self.path == "/users":
            self._send_json(200, {"items": USERS})
            return

        if self.path.startswith("/users/"):
            raw_id = self.path[len("/users/"):]
            if not raw_id.isdigit():
                self._send_error(400, "INVALID_ID", "User ID must be a positive integer.")
                return

            user_id = int(raw_id)
            user = next((u for u in USERS if u["id"] == user_id), None)
            if user is None:
                self._send_error(404, "NOT_FOUND", f"User {user_id} was not found.")
                return
            self._send_json(200, user)
            return

        self._send_error(404, "NOT_FOUND", "The requested endpoint does not exist.")

    def do_POST(self):
        global NEXT_ID
        if self.path != "/users":
            self._send_error(404, "NOT_FOUND", "The requested endpoint does not exist.")
            return

        length = int(self.headers.get("Content-Length", 0))
        try:
            data = json.loads(self.rfile.read(length).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_error(400, "INVALID_JSON", "Request body must be valid JSON.")
            return

        if not isinstance(data, dict):
            self._send_error(400, "INVALID_JSON", "Request body must be a JSON object.")
            return

        details = {}
        name = data.get("name")
        email = data.get("email")

        if not isinstance(name, str) or not name.strip():
            details["name"] = "This field is required."
        if not isinstance(email, str) or "@" not in email:
            details["email"] = "Must be a valid email address."

        if details:
            self._send_error(
                400,
                "VALIDATION_ERROR",
                "The request contains invalid data.",
                details=details,
            )
            return

        normalized_email = email.strip().lower()
        if any(u["email"] == normalized_email for u in USERS):
            self._send_error(
                409,
                "CONFLICT",
                "A user with this email already exists.",
                details={"email": "Already registered."},
            )
            return

        user = {"id": NEXT_ID, "name": name.strip(), "email": normalized_email}
        NEXT_ID += 1
        USERS.append(user)
        self._send_json(201, user)

    def do_DELETE(self):
        if self.path == "/users":
            self._send_error(
                405,
                "METHOD_NOT_ALLOWED",
                "DELETE is not allowed on /users.",
                headers={"Allow": "GET, POST"},
            )
            return
        self._send_error(404, "NOT_FOUND", "The requested endpoint does not exist.")


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), ConsistentErrorHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
