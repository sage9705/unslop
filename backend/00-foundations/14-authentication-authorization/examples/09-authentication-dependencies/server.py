"""Shared authentication helper protecting multiple routes."""

from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

ACTIVE_SESSIONS = {
    "demo-valid-token": {"id": 1, "email": "ada@example.com", "role": "member", "status": "active"}
}


class ProtectedHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _require_user(self):
        cookie = SimpleCookie()
        cookie.load(self.headers.get("Cookie", ""))
        token = cookie["session_id"].value if "session_id" in cookie else None
        user = ACTIVE_SESSIONS.get(token)
        if user is None or user["status"] != "active":
            self._send_json(401, {"error": {"code": "UNAUTHORIZED", "message": "Authentication required."}})
            return None
        return user

    def do_GET(self):
        if self.path == "/health":
            self._send_json(200, {"status": "ok"})
            return
        user = self._require_user()
        if user is None:
            return
        if self.path == "/auth/me":
            self._send_json(200, user)
            return
        if self.path == "/tasks":
            self._send_json(200, {"owner": user["email"], "items": []})
            return
        self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), ProtectedHandler).serve_forever()
