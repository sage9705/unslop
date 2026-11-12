"""Task operations and storage separated from HTTP handling."""

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute(
    """
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        priority TEXT NOT NULL DEFAULT 'medium',
        completed INTEGER NOT NULL DEFAULT 0
    )
    """
)
conn.execute("INSERT INTO tasks (title, priority, completed) VALUES ('Initial task', 'medium', 0)")
conn.commit()


def list_tasks():
    rows = conn.execute("SELECT id, title, priority, completed FROM tasks ORDER BY id").fetchall()
    return [
        {
            "id": r["id"],
            "title": r["title"],
            "priority": r["priority"],
            "completed": bool(r["completed"]),
        }
        for r in rows
    ]


def create_task(data):
    if not isinstance(data, dict):
        return None, "Request body must be a JSON object."

    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return None, "Title is required."

    priority = data.get("priority", "medium")
    if priority not in {"low", "medium", "high"}:
        return None, "Invalid priority."

    cursor = conn.execute(
        "INSERT INTO tasks (title, priority, completed) VALUES (?, ?, 0)",
        (title.strip(), priority),
    )
    conn.commit()
    return {
        "id": cursor.lastrowid,
        "title": title.strip(),
        "priority": priority,
        "completed": False,
    }, None
