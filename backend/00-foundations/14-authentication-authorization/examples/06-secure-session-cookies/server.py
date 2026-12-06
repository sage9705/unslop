"""HTTP server setting HttpOnly SameSite=Lax session cookies."""

from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import secrets

SESSIONS = {}


class CookieSessionHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload, headers=None):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        if headers:
            for k, v in headers.items():
                self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path == "/auth/login":
            token = secrets.token_urlsafe(32)
            SESSIONS[token] = {"user_id": 1, "email": "ada@example.com"}
            # In HTTPS production, also include '; Secure'
            cookie = f"session_id={token}; HttpOnly; SameSite=Lax; Path=/; Max-Age=3600"
            self._send_json(200, {"message": "Logged in"}, headers={"Set-Cookie": cookie})
            return
        self._send_json(404, {"error": "Not found"})

    def do_GET(self):
        if self.path == "/auth/me":
            raw_cookie = self.headers.get("Cookie", "")
            parsed = SimpleCookie()
            parsed.load(raw_cookie)
            token = parsed["session_id"].value if "session_id" in parsed else None
            user = SESSIONS.get(token)
            if not user:
                self._send_json(401, {"error": "Authentication required."})
                return
            self._send_json(200, user)
            return
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), CookieSessionHandler).serve_forever()
