"""Broken server with off-by-one pagination, wrong total, and missing validation."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3
from urllib.parse import parse_qs, urlparse

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT)")
conn.executemany(
    "INSERT INTO tasks (title) VALUES (?)",
    [(f"Task {i}",) for i in range(1, 13)],
)
conn.commit()


class BrokenPaginationHandler(BaseHTTPRequestHandler):
    def _send_json(self, code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/tasks":
            self._send_json(404, {"error": "Not found"})
            return

        params = parse_qs(parsed.query)
        page = int(params.get("page", ["1"])[0])
        limit = int(params.get("limit", ["5"])[0])

        # Bug 1: off-by-one offset calculation
        offset = page * limit - 1

        # Bug 2: missing ORDER BY and unvalidated limit/page
        rows = conn.execute(
            "SELECT id, title FROM tasks LIMIT ? OFFSET ?", (limit, offset)
        ).fetchall()
        items = [dict(r) for r in rows]

        # Bug 3: total counts only the current slice
        self._send_json(
            200,
            {
                "items": items,
                "pagination": {"page": page, "limit": limit, "total": len(items)},
            },
        )


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), BrokenPaginationHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
