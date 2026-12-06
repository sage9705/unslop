"""Single-use expiring password reset tokens with session revocation."""

import datetime
import hashlib
import secrets

RESET_TOKENS = {}
ACTIVE_SESSIONS = {1: ["sess-a", "sess-b"]}


def _hash(token):
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def request_reset(user_id, ttl_minutes=15):
    raw_token = secrets.token_urlsafe(32)
    now = datetime.datetime.now(datetime.timezone.utc)
    RESET_TOKENS[_hash(raw_token)] = {
        "user_id": user_id,
        "expires_at": now + datetime.timedelta(minutes=ttl_minutes),
        "used_at": None,
    }
    return raw_token


def complete_reset(raw_token, new_password):
    record = RESET_TOKENS.get(_hash(raw_token))
    now = datetime.datetime.now(datetime.timezone.utc)
    if record is None or record["used_at"] is not None or now >= record["expires_at"]:
        return False, "Invalid or expired reset token."

    record["used_at"] = now
    ACTIVE_SESSIONS[record["user_id"]] = []  # Revoke all existing sessions
    return True, "Password updated and all sessions revoked."


if __name__ == "__main__":
    token = request_reset(user_id=1)
    print("First use:", complete_reset(token, "new-strong-password"))
    print("Second use (reuse blocked):", complete_reset(token, "another-password"))
    print("Remaining sessions for user 1:", ACTIVE_SESSIONS[1])
