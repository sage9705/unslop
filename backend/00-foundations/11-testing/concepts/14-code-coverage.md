# Code Coverage

*`00-foundations/11-testing/concepts/14-code-coverage.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you find out which parts of your codebase have never been executed by your test suite at all?

---

## What Coverage Measures

**Code coverage** tracks which lines or branches of your application ran while your tests executed:
- **Line coverage:** Percentage of executable lines that ran.
- **Branch coverage:** Whether both `True` and `False` paths of `if`/`else` statements ran.

Coverage reports are great for spotting **blind spots**—for example, noticing that your `DELETE /tasks/<id>` error branch was never tested.

---

## What Coverage Does NOT Prove

> High coverage does not automatically mean good tests.

Look at this test:

```python
def test_bad():
    create_task({"title": "Learn testing"})
    # No assertions!
```

This test gives **100% line coverage** of `create_task`, yet it verifies **nothing**—`create_task` could return `None` or garbage and the test would still pass.

Use coverage to find untested code, never as a score to chase by writing shallow tests.

---

## Where This Shows Up

In `tools/05-coverage-tools.md`, you will see how `coverage.py` highlights missed lines so you can decide which missing cases actually matter.

---

## Try It

Look at a function with an `if/else` branch. Why can 100% line coverage still miss a bug if only one branch has assertions?

---

## What You Need to Understand

- Coverage measures which lines/branches were executed during tests.
- It helps find untested paths, but 100% coverage does not guarantee correctness.
- Meaningful assertions matter far more than hitting a coverage percentage.

---

## Checkpoint

1. What is the difference between line coverage and branch coverage?
2. How can a test suite have 100% line coverage and still fail to catch a bug?
