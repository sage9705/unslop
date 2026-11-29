# Debugging 02: Incorrect Expected Result

*`00-foundations/11-testing/debugging/02-incorrect-expected-result/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I wrote a test for `calculate_has_next(total, offset, limit)` and it fails on the last page (`total=10, offset=5, limit=5`)!"

## Reproduce It

```bash
python -m unittest -v
```

## Investigate

1. Check `calculate_has_next(10, 5, 5)` in [`test_expected_result.py`](./test_expected_result.py).
2. If there are 10 items (indices 0..9) and we just fetched 5 items starting at offset 5 (indices 5..9), are there any more items left?
3. Decide whether the bug is in `calculate_has_next` or the test's `assertTrue`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`5 + 5 == 10`, so there is NO next page! The test wrongly expected `True` instead of `False`. Change `assertTrue` to `assertFalse`.

</details>

## Self Check

`python -m unittest -v` passes, and all boundary cases (`offset=0`, `offset=5`, `offset=4`) are accurate.
