# Test Isolation

*`00-foundations/11-testing/concepts/09-test-isolation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Why does a test sometimes pass when you run it alone, yet fail when you run the whole test suite?

---

## Shared State Breaks Tests

Suppose Test A creates a task in a shared list or database. Test B assumes the database is empty and asserts `len(list_tasks()) == 0`:
- If Test B runs first: Test B passes, Test A passes.
- If Test A runs first: Test A creates a task, and Test B fails!

Tests that depend on execution order or leak state into other tests are unreliable.

---

## Keeping Tests Independent

**Test isolation** means every test starts with a known, clean state and does not affect any other test:
1. Create a fresh `:memory:` SQLite connection (or fresh list) in `setUp()` before each test method.
2. Close or discard temporary resources in `tearDown()` after each test method.
3. Never hardcode assumptions about data created by another test.

---

## Where This Shows Up

In `debugging/03-shared-test-state/` and `debugging/04-test-order-dependency/`, you will see how shared global lists and order-dependent tests fail—and how `setUp()` fixes them.

---

## Try It

Look at `debugging/03-shared-test-state/test_shared.py` and run it to observe how one test's side effect breaks the next.

---

## What You Need to Understand

- Every test must be independent and able to run in any order.
- Reset state (use fresh `:memory:` databases or `setUp()`/`tearDown()`) before each test.

---

## Checkpoint

1. What causes a test-order dependency?
2. How does `setUp()` in `unittest.TestCase` help isolate tests?
