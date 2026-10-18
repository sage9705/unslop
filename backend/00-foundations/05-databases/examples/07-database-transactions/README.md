# Database Transactions

*`00-foundations/05-databases/examples/07-database-transactions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates placing an order in a transaction: deduct stock, insert the order, insert order items, all committed together or rolled back on failure.

## Concepts It Demonstrates

- [`18-transactions.md`](../../concepts/18-transactions.md), BEGIN, COMMIT, ROLLBACK, ACID
- [`21-using-databases-with-python.md`](../../concepts/21-using-databases-with-python.md), sqlite3 transactions from Python

## How to Run

```bash
python place_order.py
```

## Sample Output

```
Order 5 placed for customer 3: total 43.50
Stock for product 1 is now 39.
```

## Try Changing

- Force a failure mid-transaction and confirm ROLLBACK leaves stock unchanged.
- Try placing an order without a transaction and observe the half-finished state.
- Add a CHECK constraint that prevents stock from going negative.
