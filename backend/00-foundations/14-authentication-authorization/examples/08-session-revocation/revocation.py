"""Server-side session revocation for logout and logout-all."""

import datetime

SESSIONS = {
    "tok-laptop": {"user_id": 1, "revoked_at": None},
    "tok-phone": {"user_id": 1, "revoked_at": None},
    "tok-bob": {"user_id": 2, "revoked_at": None},
}


def revoke_session(token):
    if token in SESSIONS:
        SESSIONS[token]["revoked_at"] = datetime.datetime.now(datetime.timezone.utc).isoformat()


def revoke_all_for_user(user_id):
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    for sess in SESSIONS.values():
        if sess["user_id"] == user_id and sess["revoked_at"] is None:
            sess["revoked_at"] = now


def is_active(token):
    sess = SESSIONS.get(token)
    return sess is not None and sess["revoked_at"] is None


if __name__ == "__main__":
    revoke_session("tok-laptop")
    print("Laptop active after logout?", is_active("tok-laptop"))
    print("Phone still active?", is_active("tok-phone"))
    revoke_all_for_user(1)
    print("Phone active after logout-all?", is_active("tok-phone"))
    print("Bob unaffected?", is_active("tok-bob"))
