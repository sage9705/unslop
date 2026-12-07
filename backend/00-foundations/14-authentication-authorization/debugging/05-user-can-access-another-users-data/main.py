"""Broken authorization: checks authentication but skips ownership."""

TASKS = {1: {"id": 1, "owner_id": 1, "title": "Ada confidential task"}}


def handle_get_task(task_id, current_user):
    if current_user is None:
        return 401, {"error": "Unauthorized"}
    task = TASKS.get(task_id)
    if task is None:
        return 404, {"error": "Not found"}
    # Bug: missing ownership check!
    return 200, task


if __name__ == "__main__":
    user_2 = {"id": 2, "role": "member"}
    print("User 2 reading User 1's task (should be 403!):", handle_get_task(1, user_2))
