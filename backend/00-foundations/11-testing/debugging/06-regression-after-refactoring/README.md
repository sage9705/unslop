# Debugging 06: Regression After Refactoring

*`00-foundations/11-testing/debugging/06-regression-after-refactoring/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"After we refactored `delete_task` into a helper function, our regression test `test_delete_task_does_not_remove_other_tasks` started failing!"

## Reproduce It

```bash
python -m unittest -v
```

## Investigate

1. Run the test suite to see the exact failure message.
2. Read `delete_task` in [`test_regression.py`](./test_regression.py) and spot why deleting task `1` also deletes task `10` and `11`.
3. Fix `delete_task` and re-run the test suite.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`str(task_id) not in str(t["id"])` matches `"1"` inside `"10"` and `"11"`! Compare integers directly: `t["id"] != task_id`.

</details>

## Self Check

`python -m unittest -v` passes, keeping tasks `10` and `11` intact when task `1` is deleted.
