"""Regression test ensuring PATCH preserves omitted fields."""

import unittest


def patch_task(task, updates):
    return {
        "id": task["id"],
        "title": updates.get("title", task["title"]),
        "priority": updates.get("priority", task["priority"]),
        "completed": updates.get("completed", task["completed"]),
    }


class TestTaskRegressions(unittest.TestCase):
    def test_patch_completed_does_not_reset_priority(self):
        # Regression: previously updates.get("priority", "medium") overwrote "high"
        original = {"id": 1, "title": "Fix bug", "priority": "high", "completed": False}
        updated = patch_task(original, {"completed": True})
        self.assertTrue(updated["completed"])
        self.assertEqual(updated["priority"], "high")
        self.assertEqual(updated["title"], "Fix bug")


if __name__ == "__main__":
    unittest.main()
