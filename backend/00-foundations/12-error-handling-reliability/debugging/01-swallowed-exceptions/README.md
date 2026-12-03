# Debugging 01: Swallowed Exceptions

*`00-foundations/12-error-handling-reliability/debugging/01-swallowed-exceptions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"`save_tasks()` printed `'Saved!'`, so we thought the backup succeeded—but the file is completely missing and no error was ever shown!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

If writing the tasks file fails (for example, the parent directory does not exist), the error must **not** be silently swallowed; it should be logged and propagated (or reported clearly as a failure).

## Investigate

1. Inspect `save_tasks()` in [`main.py`](./main.py).
2. Notice the bare `except Exception: pass`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Remove `except Exception: pass`. Log the failure and re-raise (or catch only the specific expected exception if you can handle it meaningfully).

</details>

## Self Check

Running `main.py` reports the failure instead of falsely printing `"Saved!"`.
