"""Simple role-based access control (RBAC) policy."""

ROLE_PERMISSIONS = {
    "member": {"tasks:read", "tasks:write"},
    "project_manager": {"tasks:read", "tasks:write", "projects:manage_members"},
    "admin": {"tasks:read", "tasks:write", "projects:manage_members", "users:manage"},
}


def authorize(user, required_permission):
    perms = ROLE_PERMISSIONS.get(user.get("role"), set())
    if required_permission not in perms:
        return 403, {"error": {"code": "FORBIDDEN", "message": "Insufficient permissions."}}
    return 200, {"allowed": True}


if __name__ == "__main__":
    member = {"id": 1, "role": "member"}
    admin = {"id": 2, "role": "admin"}
    print("Member -> users:manage:", authorize(member, "users:manage"))
    print("Admin  -> users:manage:", authorize(admin, "users:manage"))
