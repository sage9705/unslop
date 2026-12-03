"""Broken server that leaks Python tracebacks and SQL errors to HTTP clients."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3
import traceback

conn = sqlite3.connect(":memory:")


class ExposedErrorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            conn.execute("SELECT * FROM nonexistent_table").fetchall()
        except Exception as exc:
            body = json.dumps({"error": str(exc), "trace": traceback.format_exc()}).encode("utf-8")
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), ExposedErrorHandler).serve_forever()
