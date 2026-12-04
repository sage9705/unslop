# Debugging 01: SQL Injection

*`00-foundations/13-application-security/debugging/01-sql-injection/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"Our local `search_tasks()` function returns **all** tasks—even other users' private tasks—when someone searches for `' OR '1'='1`!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Searching for `' OR '1'='1` should treat it as literal text and return `[]` (0 matching tasks), never every row in the table.

## Investigate

1. Check `search_tasks()` in [`main.py`](./main.py).
2. Notice the f-string SQL query interpolating `term` directly.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Replace the f-string with a parameterized query: `conn.execute("SELECT id, title FROM tasks WHERE title LIKE ?", (f"%{term}%",))`.

</details>

## Self Check

Running `main.py` with `"' OR '1'='1"` returns `[]`, while `"SQL"` returns only the matching task.
