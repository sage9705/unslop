"""Broken Set-Cookie attributes preventing the cookie from reaching /tasks."""

from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

SESSIONS = {"tok-123": {"id": 1, "email": "ada@example.com"}}


class BrokenCookieAttrHandler(BaseHTTPRequestHandler):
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

    def do_POST(self):
        if self.path == "/auth/login":
            # Bug 1: Path=/auth prevents browser/curl from sending cookie to /tasks!
            # Bug 2: Secure flag blocks plain http://localhost in curl/local dev
            cookie = "session_id=tok-123; HttpOnly; Secure; SameSite=Lax; Path=/auth"
            self._send_json(200, {"ok": True}, headers={"Set-Cookie": cookie})
            return
        self._send_json(404, {"error": "Not found"})

    def do_GET(self):
        if self.path == "/tasks":
            c = SimpleCookie()
            c.load(self.headers.get("Cookie", ""))
            tok = c["session_id"].value if "session_id" in c else None
            if tok not in SESSIONS:
                self._send_json(401, {"error": "Missing session cookie"})
                return
            self._send_json(200, {"items": []})
            return
        self._send_json(404, {"error": "Not found"})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), BrokenCookieAttrHandler).serve_forever()
