"""Error propagation from data access -> service -> handler boundary."""


class NotFoundError(Exception):
    pass


def db_fetch_task(task_id):
    tasks = {1: {"id": 1, "title": "Write docs"}}
    if task_id not in tasks:
        raise NotFoundError(f"Task {task_id} not found.")
    return tasks[task_id]


def service_get_task(task_id):
    # Does not catch NotFoundError; lets it propagate to the boundary
    return db_fetch_task(task_id)


def handle_request(task_id):
    try:
        task = service_get_task(task_id)
        return 200, task
    except NotFoundError as exc:
        return 404, {"error": {"code": "NOT_FOUND", "message": str(exc)}}


if __name__ == "__main__":
    print("GET /tasks/1 ->", handle_request(1))
    print("GET /tasks/99 ->", handle_request(99))
