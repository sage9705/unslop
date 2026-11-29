# Debugging 01: Failing Assertion

*`00-foundations/11-testing/debugging/01-failing-assertion/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"My test `test_normalize_title` keeps failing with `AssertionError: 'learn sql' != 'Learn sql'`, and I'm not sure whether the bug is in my function or my test!"

## Reproduce It

```bash
python -m unittest -v
```

## Investigate

1. Read `normalize_title()` and `test_normalize_title()` in [`test_failing_assertion.py`](./test_failing_assertion.py).
2. Decide what `normalize_title("  Learn SQL  ")` is actually supposed to return (trimmed title, preserving case? or lowercased?).
3. Fix the discrepancy (application code vs. test expectation).

<details>
<summary>Hint, if you're genuinely stuck</summary>

`normalize_title` calls `.lower()`, turning `"Learn SQL"` into `"learn sql"`. If task titles should preserve capitalization and only strip whitespace, remove `.lower()` from `normalize_title`.

</details>

## Self Check

`python -m unittest -v` passes.
