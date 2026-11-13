"""Business logic for tasks, independent of HTTP."""

TASKS = [{"id": 1, "title": "Initial task", "priority": "medium", "completed": False}]
NEXT_ID = 2
ALLOWED_PRIORITIES = {"low", "medium", "high"}


def list_tasks():
    return list(TASKS)


def create_task(data):
    global NEXT_ID
    if not isinstance(data, dict):
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Body must be a JSON object."}

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Title is required."}

    priority = data.get("priority", "medium")
    if priority not in ALLOWED_PRIORITIES:
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Invalid priority."}

    task = {"id": NEXT_ID, "title": title.strip(), "priority": priority, "completed": False}
    NEXT_ID += 1
    TASKS.append(task)
    return task, None


def update_task(task_id, data):
    task = next((t for t in TASKS if t["id"] == task_id), None)
    if task is None:
        return None, {"status": 404, "code": "NOT_FOUND", "message": f"Task {task_id} not found."}

    if not isinstance(data, dict):
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Body must be a JSON object."}

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "completed must be boolean."}
        task["completed"] = data["completed"]

    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Title must be non-empty."}
        task["title"] = data["title"].strip()

    return task, None
