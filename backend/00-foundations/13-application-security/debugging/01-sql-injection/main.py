"""Vulnerable local SQLite search demonstrating SQL injection."""

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT)")
conn.execute("INSERT INTO tasks (title) VALUES ('Learn SQL'), ('Secret admin task')")
conn.commit()


def search_tasks(term):
    # Bug: unsafe string interpolation allows SQL injection
    query = f"SELECT id, title FROM tasks WHERE title LIKE '%{term}%'"
    return [dict(r) for r in conn.execute(query).fetchall()]


if __name__ == "__main__":
    print("Search 'SQL':", search_tasks("SQL"))
    print("Search injection payload:", search_tasks("' OR '1'='1"))
