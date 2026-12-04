"""Local demonstration of SQL injection vs. parameterized queries."""

import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row
conn.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT, role TEXT)")
conn.execute("INSERT INTO users (email, role) VALUES ('ada@example.com', 'admin'), ('bob@example.com', 'user')")
conn.commit()


def unsafe_find_user(email):
    query = f"SELECT id, email, role FROM users WHERE email = '{email}'"
    return [dict(r) for r in conn.execute(query).fetchall()]


def safe_find_user(email):
    rows = conn.execute("SELECT id, email, role FROM users WHERE email = ?", (email,)).fetchall()
    return [dict(r) for r in rows]


if __name__ == "__main__":
    payload = "' OR '1'='1"
    print("Unsafe query with injection payload:", unsafe_find_user(payload))
    print("Safe parameterized query with same payload:", safe_find_user(payload))
    print("Safe parameterized query with real email:", safe_find_user("ada@example.com"))
