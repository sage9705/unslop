"""Broken session lookup ignoring expires_at."""

import datetime

SESSIONS = {
    "tok-old": {
        "user_id": 1,
        "expires_at": datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc),
        "revoked_at": None,
    }
}


def get_session_user(token):
    sess = SESSIONS.get(token)
    # Bug: never checks sess["expires_at"]!
    return sess["user_id"] if sess else None


if __name__ == "__main__":
    print("User for expired token (should be None!):", get_session_user("tok-old"))
