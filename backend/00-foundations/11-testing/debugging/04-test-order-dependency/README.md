# Debugging 04: Test Order Dependency

*`00-foundations/11-testing/debugging/04-test-order-dependency/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"`test_2_complete_task` only passes if `test_1_create_task` runs before it—if I run `test_2_complete_task` alone, it crashes with `IndexError`!"

## Reproduce It

```bash
python -m unittest test_order.TestOrder.test_2_complete_task -v
```

## Investigate

1. Open [`test_order.py`](./test_order.py) and see how `test_2_complete_task` relies on `test_1_create_task` having populated the shared `:memory:` DB.
2. Refactor `TestOrder` so every test sets up its own data in `setUp()` (and arranges any task it needs inside the test itself).

<details>
<summary>Hint, if you're genuinely stuck</summary>

Create a fresh `:memory:` SQLite DB in `setUp()`, close it in `tearDown()`, and insert the task inside `test_2_complete_task` before completing it.

</details>

## Self Check

Running `test_2_complete_task` alone passes, and running the whole file passes.
