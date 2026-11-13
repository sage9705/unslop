"""SQLite data-access module."""

import sqlite3

_CONN = None


def init_db():
    global _CONN
    _CONN = sqlite3.connect(":memory:")
    _CONN.row_factory = sqlite3.Row
    _CONN.execute(
        """
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'medium',
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    _CONN.execute("INSERT INTO tasks (title, priority, completed) VALUES ('Initial task', 'medium', 0)")
    _CONN.commit()


def _serialize(row):
    return {
        "id": row["id"],
        "title": row["title"],
        "priority": row["priority"],
        "completed": bool(row["completed"]),
    }


def fetch_all_tasks():
    rows = _CONN.execute("SELECT id, title, priority, completed FROM tasks ORDER BY id").fetchall()
    return [_serialize(r) for r in rows]


def insert_task(title, priority):
    cursor = _CONN.execute(
        "INSERT INTO tasks (title, priority, completed) VALUES (?, ?, 0)",
        (title, priority),
    )
    _CONN.commit()
    row = _CONN.execute("SELECT id, title, priority, completed FROM tasks WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return _serialize(row)
