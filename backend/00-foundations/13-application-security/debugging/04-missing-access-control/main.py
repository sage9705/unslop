"""Broken object-level access control (IDOR) ignoring task ownership."""

TASKS = {
    1: {"id": 1, "owner_id": 1, "title": "Ada's private task"},
    2: {"id": 2, "owner_id": 2, "title": "Bob's task"},
}


def get_task(task_id, current_user_id):
    task = TASKS.get(task_id)
    if task is None:
        return 404, {"error": "Not found"}
    # Bug: never checks whether task["owner_id"] == current_user_id!
    return 200, task


if __name__ == "__main__":
    print("User 2 accessing User 1's task (should be 403!):", get_task(1, current_user_id=2))
