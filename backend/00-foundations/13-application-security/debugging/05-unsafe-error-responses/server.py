"""Server exposing internal SQL/exception details in HTTP error responses."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")


class UnsafeErrorHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            conn.execute("SELECT * FROM missing_secret_table").fetchall()
        except Exception as exc:
            body = json.dumps({"error": f"Query failed in /srv/app/db.py: {exc}"}).encode("utf-8")
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), UnsafeErrorHandler).serve_forever()
