"""Unit tests for calculator.py."""

import unittest
from calculator import add, divide


class TestCalculator(unittest.TestCase):
    def test_add_positive_numbers(self):
        # Arrange
        first, second = 5, 3
        # Act
        result = add(first, second)
        # Assert
        self.assertEqual(result, 8)

    def test_divide_normal_case(self):
        self.assertEqual(divide(10, 2), 5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()
