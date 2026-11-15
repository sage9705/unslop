"""Stateless SQLite data-access functions accepting an explicit connection."""

import sqlite3


def create_connection(db_path):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    return conn


def fetch_all_tasks(conn):
    rows = conn.execute("SELECT id, title, completed FROM tasks ORDER BY id").fetchall()
    return [{"id": r["id"], "title": r["title"], "completed": bool(r["completed"])} for r in rows]


def insert_task(conn, title):
    cursor = conn.execute("INSERT INTO tasks (title, completed) VALUES (?, 0)", (title,))
    conn.commit()
    row = conn.execute("SELECT id, title, completed FROM tasks WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return {"id": row["id"], "title": row["title"], "completed": bool(row["completed"])}
