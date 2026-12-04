"""Server accidentally exposing sensitive user columns via SELECT *."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, email TEXT, password_hash TEXT, reset_token TEXT)")
conn.execute("INSERT INTO users VALUES (1, 'Ada', 'ada@example.com', 'scrypt:abc123', 'reset-xyz-999')")
conn.commit()


class SensitiveExposureHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/users/1":
            row = conn.execute("SELECT * FROM users WHERE id = 1").fetchone()
            body = json.dumps(dict(row)).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        self.send_response(404)
        self.end_headers()


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), SensitiveExposureHandler).serve_forever()
