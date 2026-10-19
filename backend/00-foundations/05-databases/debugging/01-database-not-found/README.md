# Debugging: Database Not Found

*`00-foundations/05-databases/debugging/01-database-not-found/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I ran the shop program and it crashed: 'unable to open database file.' The file is supposed to be there."

## Reproduce It

```bash
python shop.py
```

The error is `sqlite3.OperationalError: unable to open database file`.

## Investigate

Check whether `shop.db` exists in the working directory. SQLite does not create a new database unless you connect to it with a write or create a table. If the program expects an existing database but none was initialized, it crashes.

## Fix It

1. Initialize the database first: run the schema against a new `shop.db`.
2. Or make the program initialize the database on first run if it does not exist.
3. Confirm the path is correct: build the path from `__file__` so it works from any directory.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Use `os.path.exists("shop.db")` before connecting. If it does not exist, create it with the schema. Build the path with `os.path.join(os.path.dirname(__file__), "shop.db")`.

</details>

## Self Check

```bash
ls shop.db
python shop.py
```

The file should exist. The program should start without the "unable to open" error.
