# What Is a Test?

*`00-foundations/11-testing/concepts/03-what-is-a-test.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

At the most basic level, what are the parts of a single software test?

---

## Five Parts of a Test

Consider a simple function:

```python
def add(a, b):
    return a + b
```

A test asks a concrete question: *"Does adding 5 and 3 produce 8?"*

Every test has five elements:
1. **Condition / scenario:** Adding two positive integers.
2. **Input:** `5` and `3`.
3. **Operation:** Calling `add(5, 3)`.
4. **Expected result:** `8`.
5. **Actual result:** Whatever `add(5, 3)` actually returns.

If actual == expected, the test **passes**. Otherwise, the test **fails**.

---

## Where This Shows Up

In `examples/01-testing-a-function/`, `test_calculator.py` tests `add`, `subtract`, and `divide` using these exact building blocks.

---

## Try It

Write down the 5 parts (condition, input, operation, expected result, actual result) for testing `normalize_title("  Learn SQL  ")`.

---

## What You Need to Understand

- A test compares an actual outcome against an expected outcome for a specific input and condition.
- Keep each test focused on one clear question.

---

## Checkpoint

1. What are the five parts of a test?
2. What does it mean when a test fails?
