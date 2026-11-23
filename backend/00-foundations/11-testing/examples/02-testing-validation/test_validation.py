"""Unit tests for task validation rules."""

import unittest
from validation import validate_task_payload


class TestValidation(unittest.TestCase):
    def test_valid_payload_returns_empty_errors(self):
        errors = validate_task_payload({"title": "Learn testing", "priority": "high"})
        self.assertEqual(errors, {})

    def test_empty_or_whitespace_title_fails(self):
        for bad_title in ("", "   ", None):
            errors = validate_task_payload({"title": bad_title})
            self.assertIn("title", errors)

    def test_title_at_max_length_200_passes(self):
        errors = validate_task_payload({"title": "a" * 200})
        self.assertEqual(errors, {})

    def test_title_over_200_chars_fails(self):
        errors = validate_task_payload({"title": "a" * 201})
        self.assertIn("title", errors)

    def test_invalid_priority_fails(self):
        errors = validate_task_payload({"title": "Valid", "priority": "urgent"})
        self.assertIn("priority", errors)


if __name__ == "__main__":
    unittest.main()
