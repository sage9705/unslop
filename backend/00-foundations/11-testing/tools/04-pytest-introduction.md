# Tool Guide: Pytest Introduction

*`00-foundations/11-testing/tools/04-pytest-introduction.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What Pytest Is

`pytest` is a popular third-party Python test runner. It uses plain functions and Python's built-in `assert` keyword instead of `TestCase` subclasses.

Compare `unittest` vs. `pytest`:

```python
# unittest
class TestMath(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(5, 3), 8)

# pytest
def test_add():
    assert add(5, 3) == 8
```

---

## Running Pytest

```bash
pip install pytest
pytest -v
```

`pytest` also runs existing `unittest.TestCase` suites without changes!

---

## Key Takeaway

`pytest` makes writing tests shorter and gives rich failure diffs, but it does **not** change what makes a good test: AAA structure, test isolation, edge cases, and meaningful assertions.
