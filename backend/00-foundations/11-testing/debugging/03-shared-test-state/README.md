# Debugging 03: Shared Test State

*`00-foundations/11-testing/debugging/03-shared-test-state/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"`test_empty_list` passes when I run it by itself, but fails when I run the whole test file!"

## Reproduce It

Run the whole file vs. just the one test:

```bash
python -m unittest -v
python -m unittest test_shared_state.TestTasks.test_empty_list -v
```

## Investigate

1. Look at `SHARED_TASKS = []` at the top of [`test_shared_state.py`](./test_shared_state.py).
2. Notice how `test_add_task` mutates `SHARED_TASKS` and never cleans it up.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Move `self.tasks = []` into `setUp(self)` so every test method gets a fresh, isolated list.

</details>

## Self Check

`python -m unittest -v` passes every time.
