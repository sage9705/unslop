"""Input validation helpers."""

ALLOWED_PRIORITIES = {"low", "medium", "high"}


def validate_create_task(data):
    if not isinstance(data, dict):
        return {"_body": "Request body must be a JSON object."}
    errors = {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        errors["title"] = "Must be a non-empty string."
    if "priority" in data and data["priority"] not in ALLOWED_PRIORITIES:
        errors["priority"] = "Must be one of: low, medium, high."
    return errors


def validate_update_task(data):
    if not isinstance(data, dict):
        return {"_body": "Request body must be a JSON object."}
    errors = {}
    if "title" in data and (not isinstance(data["title"], str) or not data["title"].strip()):
        errors["title"] = "Must be a non-empty string."
    if "completed" in data and not isinstance(data["completed"], bool):
        errors["completed"] = "Must be a boolean."
    if "priority" in data and data["priority"] not in ALLOWED_PRIORITIES:
        errors["priority"] = "Must be one of: low, medium, high."
    if not any(k in data for k in ("title", "completed", "priority")):
        errors["_body"] = "Provide at least one updatable field."
    return errors
