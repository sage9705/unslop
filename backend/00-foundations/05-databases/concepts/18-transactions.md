# Transactions

*`00-foundations/05-databases/concepts/18-transactions.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Several changes must happen together, or none at all. How do you guarantee that?

---

## What a Transaction Is

A **transaction** is a group of one or more SQL statements that the database treats as a single unit. Either every statement succeeds, or none do. The database guarantees this with the ACID properties:

- **Atomicity:** all or nothing.
- **Consistency:** the database moves from one valid state to another.
- **Isolation:** concurrent transactions do not interfere.
- **Durability:** committed changes survive crashes.

---

## Transaction Commands

```sql
BEGIN;
UPDATE products SET stock = stock - 1 WHERE id = 1;
INSERT INTO orders (customer_id, total) VALUES (1, 25.50);
COMMIT;
```

`BEGIN` starts the transaction. `COMMIT` saves all changes. `ROLLBACK` undoes all changes since BEGIN and leaves the database as it was.

---

## Why Transactions Matter

Placing an order requires two changes: deduct stock and create the order. If the stock deducts but the order insert fails, you have sold inventory that does not exist. If the order inserts but stock does not deduct, you have phantom inventory. A transaction ensures both happen or neither.

---

## Where This Shows Up

Bank transfers, order placement, inventory adjustments: any operation that touches multiple tables needs a transaction. Without one, a crash halfway through leaves data inconsistent.

---

## Try It

Open two database connections. Start a transaction on one, update a row, but do not commit. Read the row from the other connection. Notice it does not see the uncommitted change. Commit on the first. Read again. Now it sees the change.

---

## What You Need to Understand

- a transaction is all-or-nothing: commit or rollback
- ACID: atomicity, consistency, isolation, durability
- BEGIN starts, COMMIT saves, ROLLBACK undoes
- transactions keep multi-table operations consistent

---

## Exercise

Write a transaction that places an order: deduct stock from the product, insert the order, insert order items. Wrap it in BEGIN and COMMIT. Then simulate a failure and use ROLLBACK to confirm nothing changed.

---

## Checkpoint

Explain, in your own words:

1. What is a transaction, and what does ACID stand for?
2. What do BEGIN, COMMIT, and ROLLBACK do?
3. Why does placing an order need a transaction?
