"""Broken registration storing plaintext passwords in SQLite."""

import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT UNIQUE, password TEXT)")


def register_user(email, password):
    # Bug: stores plaintext password!
    conn.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email.lower(), password))
    conn.commit()


if __name__ == "__main__":
    register_user("ada@example.com", "MySecretPassword123!")
    print("Stored row (plaintext leak!):", conn.execute("SELECT * FROM users").fetchall())
