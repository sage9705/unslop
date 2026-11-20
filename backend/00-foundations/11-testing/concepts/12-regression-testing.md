# Regression Testing

*`00-foundations/11-testing/concepts/12-regression-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

You fixed a subtle bug today. How do you make sure nobody—including you—accidentally brings that exact bug back next month?

---

## Turning Bugs into Permanent Tests

Suppose you discover a bug: deleting task `1` also deletes task `10` because of a sloppy `str(task_id)` substring match, or `PATCH /tasks/1` resets `priority` back to `"medium"` when `priority` wasn't sent.

Here is the **regression testing** workflow:
1. **Write a test that reproduces the bug** and watch it **fail**.
2. **Fix the bug** in the application code.
3. **Run the test again** and watch it **pass**.
4. **Keep the test in your test suite forever.**

A **regression test** ensures a previously fixed bug does not reappear after future edits or refactorings.

---

## Where This Shows Up

In `examples/07-testing-regressions/test_regressions.py`, a test specifically guards against `PATCH` accidentally overwriting omitted fields.

---

## Try It

Look at `debugging/06-regression-after-refactoring/` and see how a test catches a behavioral change introduced during refactoring.

---

## What You Need to Understand

- A regression is a previously working behavior that breaks after a change.
- Writing a test that reproduces a bug before fixing it guarantees the bug stays fixed.

---

## Checkpoint

1. What is a regression test?
2. Why should you run a new regression test *before* fixing the bug?
