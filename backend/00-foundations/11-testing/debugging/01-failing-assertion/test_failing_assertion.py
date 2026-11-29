"""Failing assertion: mismatch between implementation and expectation."""

import unittest


def normalize_title(title):
    return title.strip().lower()


class TestNormalizeTitle(unittest.TestCase):
    def test_normalize_title_strips_whitespace(self):
        self.assertEqual(normalize_title("  Learn SQL  "), "Learn SQL")


if __name__ == "__main__":
    unittest.main()
