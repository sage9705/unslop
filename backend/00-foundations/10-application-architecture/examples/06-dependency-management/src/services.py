"""Business logic depending only on data_access and passed-in connection."""

from src import data_access


def list_tasks(conn):
    return data_access.fetch_all_tasks(conn)


def create_task(conn, data):
    if not isinstance(data, dict):
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Body must be a JSON object."}
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None, {"status": 400, "code": "VALIDATION_ERROR", "message": "Title is required."}
    return data_access.insert_task(conn, title.strip()), None
