# Debugging 05: Resource Not Released

*`00-foundations/12-error-handling-reliability/debugging/05-resource-not-released/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When `parse_file()` hits invalid JSON, the open file handle is never closed!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Even when `json.loads()` raises `JSONDecodeError`, the file handle must be closed (`handle.closed == True`).

## Investigate

1. Check `parse_file()` in [`main.py`](./main.py).
2. Notice `f.close()` is only called after `json.loads()`, so any exception skips it.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Use `with open(path, "r", encoding="utf-8") as f:` so Python closes `f` automatically on both success and failure.

</details>

## Self Check

Running `main.py` prints `Closed after error? True`.
