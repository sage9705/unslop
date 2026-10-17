# Python and SQLite

*`00-foundations/05-databases/examples/04-python-and-sqlite/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates using Python's sqlite3 module to connect, insert with parameters, read results, and commit writes.

## Concepts It Demonstrates

- [`21-using-databases-with-python.md`](../../concepts/21-using-databases-with-python.md), sqlite3.connect, cursor, parameterized queries, commit

## How to Run

```bash
python shop_db.py
```

## Sample Output

```
Added product: Rice bag, price 25.50, stock 40
Product 1: (1, 'Rice bag', 25.50, 40)
```

## Try Changing

- Change the parameterized query to string formatting and confirm it still works with simple input (but understand why it is unsafe).
- Add a `get_products_under_price(max_price)` function.
- Use `with conn:` instead of manual `conn.commit()`.
