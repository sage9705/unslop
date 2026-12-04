"""Intentionally vulnerable sample application for security review practice."""

import sqlite3

# Vulnerability 1: Hardcoded secret in source code
API_SECRET = "super-secret-admin-key-123"


def init_db():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, password_hash TEXT)")
    conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, owner_id INTEGER, title TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'ada@example.com', 'scrypt:secret_hash')")
    conn.execute("INSERT INTO tasks VALUES (1, 1, 'Ada private task')")
    conn.commit()
    return conn


def find_user_by_email(conn, email):
    # Vulnerability 2: SQL injection via f-string
    query = f"SELECT * FROM users WHERE email = '{email}'"
    row = conn.execute(query).fetchone()
    # Vulnerability 3: Returns password_hash directly via dict(row)
    return dict(row) if row else None


def get_task(conn, task_id, current_user_id):
    # Vulnerability 4: Missing ownership check (ignores current_user_id)
    row = conn.execute("SELECT id, owner_id, title FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return dict(row) if row else None
