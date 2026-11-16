"""Service module tightly coupled to an HTTP handler object."""


def create_task(title, http_handler):
    if not title or not title.strip():
        http_handler.send_response(400)
        return None
    task = {"id": 1, "title": title.strip(), "completed": False}
    http_handler.send_response(201)
    return task
