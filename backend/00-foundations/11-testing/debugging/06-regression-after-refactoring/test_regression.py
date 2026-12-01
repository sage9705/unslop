"""Regression caught by test suite after a refactoring mistake."""

import unittest


def delete_task(tasks, task_id):
    # Bug introduced during refactoring: substring check instead of integer equality
    return [t for t in tasks if str(task_id) not in str(t["id"])]


class TestDeleteTaskRegression(unittest.TestCase):
    def test_delete_task_does_not_remove_other_tasks(self):
        tasks = [
            {"id": 1, "title": "First"},
            {"id": 10, "title": "Tenth"},
            {"id": 11, "title": "Eleventh"},
        ]
        remaining = delete_task(tasks, 1)
        self.assertEqual([t["id"] for t in remaining], [10, 11])


if __name__ == "__main__":
    unittest.main()
