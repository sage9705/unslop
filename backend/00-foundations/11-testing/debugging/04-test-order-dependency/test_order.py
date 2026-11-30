"""Test suite with an explicit execution-order dependency."""

import sqlite3
import unittest

CONN = sqlite3.connect(":memory:")
CONN.execute("CREATE TABLE tasks (id INTEGER PRIMARY KEY, title TEXT, completed INTEGER)")


class TestOrder(unittest.TestCase):
    def test_1_create_task(self):
        CONN.execute("INSERT INTO tasks (title, completed) VALUES ('Task 1', 0)")
        CONN.commit()
        count = CONN.execute("SELECT COUNT(*) FROM tasks").fetchone()[0]
        self.assertEqual(count, 1)

    def test_2_complete_task(self):
        # Fails if run alone because it assumes test_1_create_task already ran!
        row = CONN.execute("SELECT id FROM tasks WHERE id = 1").fetchone()
        self.assertIsNotNone(row)
        CONN.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (row[0],))
        CONN.commit()


if __name__ == "__main__":
    unittest.main()
