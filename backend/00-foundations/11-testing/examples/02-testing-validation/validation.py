"""Task payload validation."""

ALLOWED_PRIORITIES = {"low", "medium", "high"}


def validate_task_payload(data):
    if not isinstance(data, dict):
        return {"_body": "Request body must be a JSON object."}

    errors = {}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        errors["title"] = "Title is required."
    elif len(title.strip()) > 200:
        errors["title"] = "Title must be at most 200 characters."

    if "priority" in data and data["priority"] not in ALLOWED_PRIORITIES:
        errors["priority"] = "Priority must be low, medium, or high."

    return errors
