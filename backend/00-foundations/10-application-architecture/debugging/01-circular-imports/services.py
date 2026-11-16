"""Service module that improperly imports from routes.py."""

from routes import format_error


def create_task(data):
    title = data.get("title", "").strip()
    if not title:
        return format_error(400, "Title is required.")
    return 201, {"id": 1, "title": title}
