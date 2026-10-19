# Exercise: Use Transactions

*`00-foundations/05-databases/exercises/08-use-transactions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice transactions: place an order by deducting stock and inserting the order atomically.

## What You Need to Build

Starting from your `products` and `orders` tables:

1. Write a Python function `place_order(customer_id, product_id, quantity)` that:
   - BEGINs a transaction
   - Checks stock; if insufficient, ROLLBACK and return False
   - Deducts stock from the product
   - Inserts the order with total = price * quantity
   - COMMITs and returns True
2. Test with sufficient stock. Confirm stock decreases and order appears.
3. Test with insufficient stock. Confirm nothing changes.
4. Test with a bad product_id. Confirm nothing changes.

## Concepts You'll Need

- [`18-transactions.md`](../../concepts/18-transactions.md)
- [`21-using-databases-with-python.md`](../../concepts/21-using-databases-with-python.md)

## Self Check

```python
import sqlite3
conn = sqlite3.connect("shop.db")
cur = conn.cursor()
cur.execute("SELECT stock FROM products WHERE id = 1")
print(cur.fetchone()[0])
conn.close()
```

Stock should reflect successful orders and remain unchanged for failed ones.

## Verify

Run from inside the folder:

```bash
python test_transactions.py
```

Should print "All checks passed."
