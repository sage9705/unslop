"""Application logic coordinating validation and data access."""

from src import data_access, validation


def list_tasks():
    return data_access.fetch_all_tasks()


def create_task(data):
    errors = validation.validate_create_task(data)
    if errors:
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Invalid data.", "details": errors}

    task = data_access.insert_task(data["title"].strip(), data.get("priority", "medium"))
    return task, None


def update_task(task_id, data):
    existing = data_access.fetch_task_by_id(task_id)
    if existing is None:
        return None, {"status": 404, "code": "NOT_FOUND", "message": f"Task {task_id} not found."}

    errors = validation.validate_update_task(data)
    if errors:
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Invalid data.", "details": errors}

    updated = data_access.update_task(
        task_id,
        title=data["title"].strip() if "title" in data else existing["title"],
        priority=data.get("priority", existing["priority"]),
        completed=data.get("completed", existing["completed"]),
    )
    return updated, None
