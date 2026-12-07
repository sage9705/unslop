"""Broken logout that only clears the browser cookie without revoking server session."""

from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

SESSIONS = {"demo-tok": {"user_id": 1, "email": "ada@example.com"}}


class BrokenLogoutHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload, headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if headers:
            for k, v in headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def _get_token(self):
        c = SimpleCookie()
        c.load(self.headers.get("Cookie", ""))
        return c["session_id"].value if "session_id" in c else None

    def do_POST(self):
        if self.path == "/auth/logout":
            # Bug: clears cookie on client, but leaves session active in SESSIONS!
            self._send_json(
                200,
                {"message": "Logged out"},
                headers={"Set-Cookie": "session_id=; HttpOnly; Path=/; Max-Age=0"},
            )
            return
        self._send_json(404, {"error": "Not found"})

    def do_GET(self):
        if self.path == "/auth/me":
            user = SESSIONS.get(self._get_token())
            if not user:
                self._send_json(401, {"error": "Unauthorized"})
                return
            self._send_json(200, user)
            return
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), BrokenLogoutHandler).serve_forever()
