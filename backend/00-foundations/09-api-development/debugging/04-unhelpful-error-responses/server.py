"""Broken server with wrong status codes, inconsistent errors, and leaked tracebacks."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import traceback


class UnhelpfulErrorHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/tasks/999":
            self._send_json(404, {"msg": "nope"})
            return

        if self.path == "/boom":
            try:
                1 / 0
            except Exception:
                self._send_json(500, {"traceback": traceback.format_exc()})
            return

        self._send_json(404, {"msg": "not found"})

    def do_POST(self):
        if self.path == "/tasks":
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            if not data.get("title"):
                self._send_json(200, {"error": "bad"})
                return
            self._send_json(201, {"id": 1, "title": data["title"]})


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), UnhelpfulErrorHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
