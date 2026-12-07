"""Broken password reset allowing a token to be reused multiple times."""

import datetime

RESET_TOKENS = {
    "reset-tok-abc": {
        "user_id": 1,
        "expires_at": datetime.datetime(2027, 1, 1, tzinfo=datetime.timezone.utc),
        "used_at": None,
    }
}


def reset_password(token, new_password):
    record = RESET_TOKENS.get(token)
    now = datetime.datetime.now(datetime.timezone.utc)
    if record is None or now >= record["expires_at"]:
        return False, "Invalid or expired token."
    # Bug: never checks or sets record["used_at"]!
    return True, f"Password updated for user {record['user_id']}"


if __name__ == "__main__":
    print("Use 1:", reset_password("reset-tok-abc", "first-new-pass"))
    print("Use 2 (should be rejected!):", reset_password("reset-tok-abc", "hijacked-pass"))
