"""Unit tests for TaskService business rules."""

import unittest
from tasks import TaskService


class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.service = TaskService()

    def test_create_task_sets_defaults(self):
        task = self.service.create_task("  Write unit tests  ")
        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Write unit tests")
        self.assertEqual(task["priority"], "medium")
        self.assertFalse(task["completed"])

    def test_complete_task_marks_completed_true(self):
        created = self.service.create_task("Finish module")
        updated = self.service.complete_task(created["id"])
        self.assertTrue(updated["completed"])

    def test_complete_missing_task_raises_lookup_error(self):
        with self.assertRaises(LookupError):
            self.service.complete_task(999)


if __name__ == "__main__":
    unittest.main()
