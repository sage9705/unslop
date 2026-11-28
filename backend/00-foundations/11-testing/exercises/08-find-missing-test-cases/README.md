# Exercise 08: Find Missing Test Cases

*`00-foundations/11-testing/exercises/08-find-missing-test-cases/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Read [`tasks_app.py`](./tasks_app.py) and its existing [`test_tasks_app.py`](./test_tasks_app.py). The existing tests pass, but important behaviors and edge cases are completely untested!

## What You Need to Do

1. Run `python -m unittest -v` to see the current passing tests.
2. Read `tasks_app.py` carefully and list every untested behavior (negative cases, boundaries, `filter_tasks`, `delete_task`, missing IDs).
3. Add the missing tests to `test_tasks_app.py`—and see if any of your new tests uncover a subtle bug in `tasks_app.py`!
