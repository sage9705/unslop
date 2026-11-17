"""Low-cohesion grab-bag module mixing unrelated responsibilities."""

import json


def is_valid_email(email):
    return isinstance(email, str) and "@" in email and "." in email


def fetch_tasks(conn):
    return [dict(r) for r in conn.execute("SELECT id, title FROM tasks").fetchall()]


def json_response(handler, status, payload):
    body = json.dumps(payload).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


def default_task_priority(urgent=False):
    return "high" if urgent else "medium"
