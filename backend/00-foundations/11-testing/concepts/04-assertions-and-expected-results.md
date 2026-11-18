# Assertions and Expected Results

*`00-foundations/11-testing/concepts/04-assertions-and-expected-results.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How does a test program automatically check whether the actual result matches what you expected?

---

## What an Assertion Is

An **assertion** is a statement that checks whether a condition is true. In plain Python:

```python
assert add(5, 3) == 8
```

If `add(5, 3)` returns `8`, execution continues silently. If it returns `7`, Python raises an `AssertionError` and the test fails.

---

## Common Types of Assertions

In Python's `unittest.TestCase`, you have expressive assertion methods that print both actual and expected values on failure:

- **Equality:** `self.assertEqual(actual, expected)`
- **Inequality:** `self.assertNotEqual(actual, unexpected)`
- **Boolean conditions:** `self.assertTrue(condition)` / `self.assertFalse(condition)`
- **None checks:** `self.assertIsNone(value)` / `self.assertIsNotNone(value)`
- **Membership:** `self.assertIn("title", errors)`
- **Expected exceptions:**
  ```python
  with self.assertRaises(ValueError):
      divide(10, 0)
  ```

---

## Meaningful Failure Messages

When a test fails, you want to know *why* without guessing. Using `self.assertEqual(result, 8)` prints `AssertionError: 7 != 8`, which is much clearer than `assert result == 8` saying only `AssertionError`. You can also pass a message: `self.assertEqual(status, 201, "Expected 201 Created for valid task")`.

---

## Where This Shows Up

In `examples/02-testing-validation/test_validation.py`, assertions verify both valid return values and specific error keys in `details`.

---

## Try It

What assertion would you write to verify that `validate_title("")` returns a dictionary containing the key `"title"`?

---

## What You Need to Understand

- Assertions check that actual results match expected results and fail loudly when they don't.
- Use specific assertions (`assertEqual`, `assertIn`, `assertRaises`) so failures are easy to diagnose.

---

## Checkpoint

1. What happens when an assertion evaluates to `False`?
2. How do you assert in `unittest` that a function raises a `ValueError`?
