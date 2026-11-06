"""Filtering, allowlisted sorting, and pagination backed by SQLite."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import sqlite3
from urllib.parse import parse_qs, urlparse

ALLOWED_PRIORITIES = {"low", "medium", "high"}
ALLOWED_SORTS = {
    "id": "id ASC",
    "-id": "id DESC",
    "created_at": "created_at ASC, id ASC",
    "-created_at": "created_at DESC, id DESC",
    "priority": "CASE priority WHEN 'low' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END ASC, id ASC",
    "-priority": "CASE priority WHEN 'low' THEN 1 WHEN 'medium' THEN 2 ELSE 3 END DESC, id ASC",
}


def init_db():
    """Create an in-memory SQLite database with seeded tasks."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            priority TEXT NOT NULL DEFAULT 'medium',
            created_at TEXT NOT NULL
        )
        """
    )
    seed = [
        ("Design API resources", 1, "high", "2026-10-01T09:00:00Z"),
        ("Write validation rules", 0, "high", "2026-10-02T10:00:00Z"),
        ("Add pagination", 0, "medium", "2026-10-03T11:00:00Z"),
        ("Clean up README", 1, "low", "2026-10-04T12:00:00Z"),
        ("Review error responses", 0, "high", "2026-10-05T13:00:00Z"),
    ]
    conn.executemany(
        "INSERT INTO tasks (title, completed, priority, created_at) VALUES (?, ?, ?, ?)",
        seed,
    )
    conn.commit()
    return conn


DB = init_db()


def serialize_task(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "completed": bool(row["completed"]),
        "priority": row["priority"],
        "created_at": row["created_at"],
    }


class FilteringSortingHandler(BaseHTTPRequestHandler):
    """Handle GET /tasks with validated filter, sort, and pagination params."""

    def _send_json(self, status_code, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path != "/tasks":
            self._send_json(404, {"error": {"code": "NOT_FOUND", "message": "Not found."}})
            return

        params = parse_qs(parsed.query)
        clauses = []
        sql_params = []
        errors = {}

        if "completed" in params:
            raw = params["completed"][0].lower()
            if raw == "true":
                clauses.append("completed = ?")
                sql_params.append(1)
            elif raw == "false":
                clauses.append("completed = ?")
                sql_params.append(0)
            else:
                errors["completed"] = "Must be 'true' or 'false'."

        if "priority" in params:
            priority = params["priority"][0]
            if priority in ALLOWED_PRIORITIES:
                clauses.append("priority = ?")
                sql_params.append(priority)
            else:
                errors["priority"] = "Must be one of: low, medium, high."

        sort_key = params.get("sort", ["id"])[0]
        if sort_key not in ALLOWED_SORTS:
            errors["sort"] = f"Must be one of: {', '.join(sorted(ALLOWED_SORTS))}."

        try:
            limit = int(params.get("limit", ["20"])[0])
            offset = int(params.get("offset", ["0"])[0])
            if limit < 1 or limit > 100:
                errors["limit"] = "Must be between 1 and 100."
            if offset < 0:
                errors["offset"] = "Must be 0 or greater."
        except ValueError:
            errors["pagination"] = "limit and offset must be integers."

        if errors:
            self._send_json(
                400,
                {
                    "error": {
                        "code": "INVALID_QUERY",
                        "message": "Invalid query parameters.",
                        "details": errors,
                    }
                },
            )
            return

        where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        order_sql = ALLOWED_SORTS[sort_key]

        total = DB.execute(
            f"SELECT COUNT(*) AS count FROM tasks {where_sql}", sql_params
        ).fetchone()["count"]

        rows = DB.execute(
            f"SELECT id, title, completed, priority, created_at FROM tasks {where_sql} ORDER BY {order_sql} LIMIT ? OFFSET ?",
            [*sql_params, limit, offset],
        ).fetchall()

        items = [serialize_task(r) for r in rows]
        self._send_json(
            200,
            {
                "items": items,
                "pagination": {
                    "limit": limit,
                    "offset": offset,
                    "total": total,
                    "has_next": offset + len(items) < total,
                },
            },
        )


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), FilteringSortingHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
