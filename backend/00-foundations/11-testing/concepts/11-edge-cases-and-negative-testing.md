# Edge Cases and Negative Testing

*`00-foundations/11-testing/concepts/11-edge-cases-and-negative-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If you only test `create_task("Learn Python")`, what bugs are still hiding in your code?

---

## Beyond the Happy Path

Beginners often test only the **happy path** (valid inputs that succeed). Real users and buggy clients send unexpected inputs:

```python
create_task("")         # empty string
create_task("   ")      # whitespace only
create_task(None)       # wrong type
create_task("a" * 201)  # just past max length
```

**Negative testing** verifies that your application **rejects invalid input and invalid state cleanly**—returning `400`, `404`, or `409` instead of crashing with `500` or saving bad data.

---

## What to Test

1. **Empty / missing inputs:** `""`, `"   "`, missing required keys, `None`.
2. **Invalid types:** `"true"` instead of `True`, `"abc"` for an integer ID.
3. **Boundary values:** Length `0`, `1`, `200`, `201`; `limit=0`, `limit=1`, `limit=100`, `limit=101`.
4. **Missing / invalid state:** Updating a deleted task (`404`), creating a task for a non-existent project (`404`), duplicate email (`409`).

---

## Where This Shows Up

In `examples/06-testing-errors/test_errors.py`, tests explicitly verify `400`, `404`, and `409` error envelopes and boundary lengths.

---

## Try It

List 4 negative test cases for `GET /tasks?limit=20&offset=0`.

---

## What You Need to Understand

- Happy-path tests alone leave validation and error handling unverified.
- Test empty values, wrong types, boundary limits, and expected error responses.

---

## Checkpoint

1. What is negative testing?
2. For a title with max length 200, what boundary lengths should you test?
