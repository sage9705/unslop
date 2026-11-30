"""Tests failing due to shared module-level mutable state."""

import unittest

SHARED_TASKS = []


class TestTasks(unittest.TestCase):
    def test_add_task(self):
        SHARED_TASKS.append({"id": 1, "title": "First"})
        self.assertEqual(len(SHARED_TASKS), 1)

    def test_empty_list(self):
        self.assertEqual(len(SHARED_TASKS), 0)


if __name__ == "__main__":
    unittest.main()
