"""HTTP error boundary translating domain and unexpected errors safely."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


class NotFoundError(Exception):
    pass


class ApiHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_error(self, status, code, message):
        self._send_json(status, {"error": {"code": code, "message": message}})

    def do_GET(self):
        try:
            if self.path == "/tasks/1":
                self._send_json(200, {"id": 1, "title": "Safe error boundary"})
                return
            if self.path == "/crash":
                raise RuntimeError("Simulated database connection failure")
            raise NotFoundError("The requested resource was not found.")
        except NotFoundError as exc:
            self._send_error(404, "NOT_FOUND", str(exc))
        except Exception:
            logging.exception("Unhandled error handling GET %s", self.path)
            self._send_error(500, "INTERNAL_ERROR", "An unexpected error occurred.")


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), ApiHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
