# Debugging 04: Incomplete Database Operation

*`00-foundations/12-error-handling-reliability/debugging/04-incomplete-database-operation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When `transfer(100)` fails halfway through, Account A loses 100 and Account B never receives it!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

If step 2 fails, step 1 must be rolled back so Account A stays at `500` and Account B stays at `200`.

## Investigate

1. Check `transfer()` in [`main.py`](./main.py).
2. Notice `conn.commit()` is called **between** step 1 and step 2 instead of wrapping both steps in one transaction.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Remove the intermediate `conn.commit()` and wrap both `UPDATE` statements inside `with conn:` (or `try: ... conn.commit() except: conn.rollback(); raise`).

</details>

## Self Check

Running `main.py` prints `After failed transfer: {'A': 500, 'B': 200}`.
