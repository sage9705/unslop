"""Safe HTTP error responses with security headers and no leaked tracebacks."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging

logging.basicConfig(level=logging.INFO)


class SafeServerHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        try:
            if self.path == "/boom":
                raise RuntimeError("Internal DB credentials=/secret/path failed")
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
        except Exception:
            logging.exception("Unexpected error on %s", self.path)
            self._send_json(500, {"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred."}})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), SafeServerHandler).serve_forever()
