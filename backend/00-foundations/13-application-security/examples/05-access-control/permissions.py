"""Object-level ownership enforcement preventing IDOR."""

PROJECTS = {
    10: {"id": 10, "owner_id": 1, "name": "Ada's Secret Roadmap"},
    20: {"id": 20, "owner_id": 2, "name": "Bob's Notes"},
}


def get_project_for_user(project_id, current_user_id):
    project = PROJECTS.get(project_id)
    if project is None:
        return 404, {"error": {"code": "NOT_FOUND", "message": "Project not found."}}
    if project["owner_id"] != current_user_id:
        return 403, {"error": {"code": "FORBIDDEN", "message": "You do not have access to this project."}}
    return 200, project


if __name__ == "__main__":
    print("User 1 requesting Project 10:", get_project_for_user(10, current_user_id=1))
    print("User 2 requesting Project 10:", get_project_for_user(10, current_user_id=2))
