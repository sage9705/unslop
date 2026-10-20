# Debugging: Data Not Persisting

*`00-foundations/05-databases/debugging/05-data-not-persisting/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I inserted data with Python, but when I run the program again, the data is gone."

## Reproduce It

```bash
python insert_data.py
sqlite3 shop.db "SELECT * FROM products;"
```

The row appears after insert. Run the program again, or open a new connection, and the row is missing.

## Investigate

SQLite does not save changes until you call `conn.commit()`. Without commit, changes are rolled back when the connection closes. Also check that you are connecting to the same database file each time.

## Fix It

1. Call `conn.commit()` after every write (INSERT, UPDATE, DELETE).
2. Or use `with conn:` which commits automatically on success.
3. Confirm the path is the same file across runs.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Add `conn.commit()` right after your `cur.execute()` for writes. Then reopen the database and confirm the data is there.

</details>

## Self Check

```bash
python insert_data.py
sqlite3 shop.db "SELECT COUNT(*) FROM products;"
```

The count should include your inserted row, and it should remain on the next run.
