"""Test with an incorrect expected result."""

import unittest


def calculate_has_next(total, offset, limit):
    return offset + limit < total


class TestPaginationHelper(unittest.TestCase):
    def test_last_exact_page(self):
        # 10 items total, fetched items 5..9 (offset=5, limit=5) -> no more pages!
        self.assertTrue(calculate_has_next(total=10, offset=5, limit=5))


if __name__ == "__main__":
    unittest.main()
