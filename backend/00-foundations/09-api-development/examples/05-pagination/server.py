"""Limit/offset pagination on GET /tasks with validation and metadata."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from urllib.parse import parse_qs, urlparse

DEFAULT_LIMIT = 10
MAX_LIMIT = 50

TASKS = [
    {"id": i, "title": f"Task #{i}", "completed": (i % 3 == 0)}
    for i in range(1, 56)
]


def parse_int_param(params, name, default, min_val, max_val=None):
    """Parse and range-check an integer query parameter."""
    if name not in params:
        return default, None
    raw = params[name][0]
    try:
        value = int(raw)
    except ValueError:
        return None, f"'{name}' must be an integer."
    if value < min_val:
        return None, f"'{name}' must be at least {min_val}."
    if max_val is not None and value > max_val:
        return None, f"'{name}' must be at most {max_val}."
    return value, None


class PaginationHandler(BaseHTTPRequestHandler):
    """Handle paginated GET /tasks requests."""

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
        limit, limit_err = parse_int_param(params, "limit", DEFAULT_LIMIT, 1, MAX_LIMIT)
        offset, offset_err = parse_int_param(params, "offset", 0, 0)

        details = {}
        if limit_err:
            details["limit"] = limit_err
        if offset_err:
            details["offset"] = offset_err
        if details:
            self._send_json(
                400,
                {
                    "error": {
                        "code": "INVALID_QUERY",
                        "message": "Invalid pagination parameters.",
                        "details": details,
                    }
                },
            )
            return

        ordered = sorted(TASKS, key=lambda t: t["id"])
        total = len(ordered)
        items = ordered[offset : offset + limit]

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
    server = HTTPServer(("localhost", 8000), PaginationHandler)
    print("Listening on http://localhost:8000")
    server.serve_forever()
