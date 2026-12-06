"""Server-side sessions storing SHA-256 token hashes in SQLite."""

import datetime
import hashlib
import secrets
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    """
    CREATE TABLE sessions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        token_hash TEXT NOT NULL UNIQUE,
        created_at TEXT NOT NULL,
        expires_at TEXT NOT NULL,
        revoked_at TEXT
    )
    """
)


def _hash_token(raw_token):
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


def create_session(user_id, ttl_minutes=60):
    raw_token = secrets.token_urlsafe(32)
    now = datetime.datetime.now(datetime.timezone.utc)
    expires = now + datetime.timedelta(minutes=ttl_minutes)
    conn.execute(
        "INSERT INTO sessions (user_id, token_hash, created_at, expires_at) VALUES (?, ?, ?, ?)",
        (user_id, _hash_token(raw_token), now.isoformat(), expires.isoformat()),
    )
    conn.commit()
    return raw_token


def lookup_session(raw_token):
    row = conn.execute(
        "SELECT id, user_id, expires_at, revoked_at FROM sessions WHERE token_hash = ?",
        (_hash_token(raw_token),),
    ).fetchone()
    return dict(row) if row else None


if __name__ == "__main__":
    cookie_token = create_session(user_id=42)
    print("Cookie sent to client:", cookie_token[:16] + "...")
    print("Resolved session record:", lookup_session(cookie_token))
