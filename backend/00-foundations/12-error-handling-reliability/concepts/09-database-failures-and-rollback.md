# Database Failures and Rollback

*`00-foundations/12-error-handling-reliability/concepts/09-database-failures-and-rollback.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens if your application performs two SQL updates that must succeed together, and the second one fails?

---

## Protecting Data Consistency with Transactions

Imagine transferring 100 between two accounts:
```
Account A: 500
Account B: 200
```

1. `UPDATE accounts SET balance = balance - 100 WHERE id = 'A'` (succeeds)
2. `UPDATE accounts SET balance = balance + 100 WHERE id = 'B'` (fails!)

Without a **transaction** and **rollback**, 100 vanishes from Account A and never arrives in Account B.

In SQLite, wrapping multi-step writes in a transaction guarantees **all-or-nothing** execution:

```python
try:
    with conn:  # SQLite context manager commits on success, rolls back on exception!
        conn.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, src))
        conn.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, dst))
except sqlite3.Error:
    # Account A is back to 500; Account B is still 200
    raise
```

---

## Where This Shows Up

In `examples/05-database-rollback/main.py`, a multi-step operation fails on step 2 and `conn.rollback()` (or `with conn:`) restores the database to its exact starting state.

---

## Try It

Run `examples/05-database-rollback/main.py` and observe that both balances remain unchanged when step 2 fails.

---

## What You Need to Understand

- Multi-step database changes that belong together must run inside a transaction.
- On success, `commit()` saves all changes; on failure, `rollback()` undoes partial changes.
- In Python's `sqlite3`, `with conn:` automatically commits or rolls back transactions.

---

## Checkpoint

1. What happens to database state if step 2 of a 2-step update fails without a transaction?
2. What does `with conn:` do in Python's `sqlite3` when an exception is raised inside the block?
