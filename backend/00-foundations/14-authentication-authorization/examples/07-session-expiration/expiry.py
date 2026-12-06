"""Session validation checking both idle timeout and absolute expiration."""

import datetime


def is_session_valid(session, now, idle_limit_minutes=30):
    if session["revoked_at"] is not None:
        return False, "Session was revoked."
    if now >= session["expires_at"]:
        return False, "Session exceeded absolute lifetime."
    if now - session["last_seen_at"] > datetime.timedelta(minutes=idle_limit_minutes):
        return False, "Session timed out due to inactivity."
    return True, "Active"


if __name__ == "__main__":
    t0 = datetime.datetime(2026, 12, 1, 10, 0, tzinfo=datetime.timezone.utc)
    sess = {
        "revoked_at": None,
        "last_seen_at": t0,
        "expires_at": t0 + datetime.timedelta(hours=24),
    }
    print("At +10m:", is_session_valid(sess, t0 + datetime.timedelta(minutes=10)))
    print("At +45m (idle):", is_session_valid(sess, t0 + datetime.timedelta(minutes=45)))
    print("At +25h (absolute):", is_session_valid(sess, t0 + datetime.timedelta(hours=25)))
