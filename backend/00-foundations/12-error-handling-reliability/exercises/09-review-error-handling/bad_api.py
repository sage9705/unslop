"""Deliberately flawed API demonstrating unsafe error-handling patterns."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL)")


class BadErrorHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        try:
            length = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(length).decode("utf-8"))
            f = open("audit.log", "a", encoding="utf-8")
            f.write(f"Creating {data['title']}\n")
            conn.execute("INSERT INTO tasks (title) VALUES (?)", (data["title"],))
            conn.commit()
            f.close()
            self._send_json(200, {"ok": True, "data": data})
        except Exception as exc:
            # Dangerous: swallows every error and returns 200 OK with internal details!
            self._send_json(200, {"ok": True, "data": None, "debug": str(exc)})


if __name__ == "__main__":
    HTTPServer(("localhost", 8000), BadErrorHandler).serve_forever()
