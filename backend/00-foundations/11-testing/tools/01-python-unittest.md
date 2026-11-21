# Tool Guide: Python `unittest`

*`00-foundations/11-testing/tools/01-python-unittest.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Is

`unittest` is built into Python's standard library. You can write and run full test suites without installing any third-party packages.

---

## Basic Structure

```python
import unittest
from calculator import add


class TestCalculator(unittest.TestCase):
    def setUp(self):
        # Runs before EACH test_* method
        self.base = 10

    def tearDown(self):
        # Runs after EACH test_* method (cleanup)
        pass

    def test_add_positive_numbers(self):
        self.assertEqual(add(5, 3), 8)

    def test_add_with_setup_value(self):
        self.assertEqual(add(self.base, 2), 12)


if __name__ == "__main__":
    unittest.main()
```

---

## Key Rules

1. Subclass `unittest.TestCase`.
2. Name every test method starting with `test_`. (Methods without `test_` are ignored as helpers.)
3. Use `self.assertEqual`, `self.assertTrue`, `self.assertFalse`, `self.assertIn`, `self.assertIsNone`, and `self.assertRaises`.
4. Use `setUp()` and `tearDown()` to keep every test isolated.
