"""Incomplete test suite: only tests the happy path of create_task."""

import unittest
from tasks_app import TaskManager


class TestTaskManager(unittest.TestCase):
    def test_create_task_happy_path(self):
        manager = TaskManager()
        task = manager.create_task("Write tests")
        self.assertEqual(task["title"], "Write tests")


if __name__ == "__main__":
    unittest.main()
