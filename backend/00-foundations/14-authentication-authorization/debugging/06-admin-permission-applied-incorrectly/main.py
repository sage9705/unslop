"""Broken RBAC check allowing members into admin endpoints."""

USERS = [{"id": 1, "email": "ada@example.com", "role": "admin"}, {"id": 2, "email": "bob@example.com", "role": "member"}]


def list_all_users(current_user):
    # Bug: allows 'member' in the allowed roles set!
    if current_user.get("role") not in {"admin", "member"}:
        return 403, {"error": "Forbidden"}
    return 200, {"items": USERS}


if __name__ == "__main__":
    member = {"id": 2, "role": "member"}
    print("Member calling admin route (should be 403!):", list_all_users(member))
