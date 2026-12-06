"""Object-level ownership and project-membership authorization."""

PROJECT_MEMBERS = {
    10: {1, 3},  # Users 1 and 3 belong to project 10
    20: {2},     # Only user 2 belongs to project 20
}
TASKS = {
    45: {"id": 45, "project_id": 10, "owner_id": 1, "title": "Build auth"},
}


def get_task_authorized(task_id, current_user):
    task = TASKS.get(task_id)
    if task is None:
        return 404, {"error": "Task not found."}

    uid = current_user["id"]
    is_owner = task["owner_id"] == uid
    is_member = uid in PROJECT_MEMBERS.get(task["project_id"], set())
    if not (is_owner or is_member or current_user["role"] == "admin"):
        return 403, {"error": "Forbidden."}
    return 200, task


if __name__ == "__main__":
    print("User 1 (owner):", get_task_authorized(45, {"id": 1, "role": "member"}))
    print("User 3 (project member):", get_task_authorized(45, {"id": 3, "role": "member"}))
    print("User 2 (unrelated):", get_task_authorized(45, {"id": 2, "role": "member"}))
