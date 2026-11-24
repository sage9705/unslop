"""Integration tests for SQLite operations."""

import sqlite3
import unittest
from database import create_test_db, insert_project, insert_task


class TestDatabaseOperations(unittest.TestCase):
    def setUp(self):
        self.conn = create_test_db()
        self.project_id = insert_project(self.conn, "Test Project")

    def tearDown(self):
        self.conn.close()

    def test_insert_task_persists_with_boolean_completed(self):
        task = insert_task(self.conn, self.project_id, "Write DB test")
        self.assertEqual(task["project_id"], self.project_id)
        self.assertEqual(task["title"], "Write DB test")
        self.assertIs(task["completed"], False)

    def test_insert_task_with_missing_project_raises_integrity_error(self):
        with self.assertRaises(sqlite3.IntegrityError):
            insert_task(self.conn, 999, "Orphan task")


if __name__ == "__main__":
    unittest.main()
