"""Business logic calling db.py without knowing SQL."""

from src import db

ALLOWED_PRIORITIES = {"low", "medium", "high"}


def list_tasks():
    return db.fetch_all_tasks()


def create_task(data):
    if not isinstance(data, dict):
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Body must be a JSON object."}

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Title is required."}

    priority = data.get("priority", "medium")
    if priority not in ALLOWED_PRIORITIES:
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Invalid priority."}

    task = db.insert_task(title.strip(), priority)
    return task, None
