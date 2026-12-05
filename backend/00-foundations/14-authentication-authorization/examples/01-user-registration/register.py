"""User registration with email normalization, scrypt hashing, and safe output."""

import hashlib
import secrets
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    """
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'active'
    )
    """
)


def hash_password(password):
    salt = secrets.token_bytes(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return f"{salt.hex()}${derived.hex()}"


def register_user(email, password):
    if not isinstance(email, str) or "@" not in email:
        return 400, {"error": "Valid email required."}
    if not isinstance(password, str) or len(password) < 8:
        return 400, {"error": "Password must be at least 8 characters."}

    normalized = email.strip().lower()
    try:
        cursor = conn.execute(
            "INSERT INTO users (email, password_hash, status) VALUES (?, ?, 'active')",
            (normalized, hash_password(password)),
        )
        conn.commit()
    except sqlite3.IntegrityError:
        return 409, {"error": "Unable to register with this email."}

    row = conn.execute("SELECT id, email, status FROM users WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return 201, dict(row)


if __name__ == "__main__":
    print("Register 1:", register_user("  Ada@Example.com ", "correct-horse-123"))
    print("Register duplicate:", register_user("ada@example.com", "another-pass-456"))
