"""SQLite data-access operations with foreign keys."""

import sqlite3


def create_test_db():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("CREATE TABLE projects (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)")
    conn.execute(
        """
        CREATE TABLE tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            FOREIGN KEY (project_id) REFERENCES projects(id)
        )
        """
    )
    conn.commit()
    return conn


def insert_project(conn, name):
    cursor = conn.execute("INSERT INTO projects (name) VALUES (?)", (name,))
    conn.commit()
    return cursor.lastrowid


def insert_task(conn, project_id, title):
    cursor = conn.execute(
        "INSERT INTO tasks (project_id, title, completed) VALUES (?, ?, 0)",
        (project_id, title),
    )
    conn.commit()
    row = conn.execute("SELECT id, project_id, title, completed FROM tasks WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return {
        "id": row["id"],
        "project_id": row["project_id"],
        "title": row["title"],
        "completed": bool(row["completed"]),
    }
