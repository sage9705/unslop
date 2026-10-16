# Updating and Deleting Data

*`00-foundations/05-databases/concepts/12-updating-and-deleting-data.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Data changes. How do you modify or remove rows without destroying everything?

---

## Updating Data

Use UPDATE to change existing rows:

```sql
UPDATE products
SET price = 22.00
WHERE id = 1;
```

This changes the `price` of the row where `id` is 1. Only that row changes. Other rows are untouched.

You can update multiple columns:

```sql
UPDATE products
SET price = 22.00, stock = 35
WHERE id = 1;
```

---

## The Danger of UPDATE Without WHERE

If you omit WHERE, every row is updated:

```sql
UPDATE products SET price = 22.00;
```

Every product now costs $22.00. This is a common and devastating mistake. Always write WHERE first, then the SET clause.

---

## Deleting Data

Use DELETE to remove rows:

```sql
DELETE FROM products WHERE id = 1;
```

Only the row where `id` is 1 is removed. Without WHERE, every row is deleted. The table remains, but it is empty.

---

## Where This Shows Up

The shop updates a product's price when it changes. It updates stock after a sale. It deletes a product when it is discontinued. Each operation targets one row, never all rows by accident.

---

## Try It

Create a table with three rows. Update one row's value. Read it to confirm. Update every row's value (omit WHERE on purpose) and confirm all changed. Then delete one row and read the table to confirm only one is gone.

---

## What You Need to Understand

- UPDATE changes existing rows; WHERE limits which rows
- UPDATE without WHERE changes every row
- DELETE removes rows; WHERE limits which rows
- DELETE without WHERE removes every row

---

## Exercise

Create an `orders` table. Insert five orders. Update one order's total. Delete one order. Confirm the others are untouched. Then accidentally run UPDATE without WHERE and observe what happens. Restore from your seed data.

---

## Checkpoint

Explain, in your own words:

1. What does UPDATE do, and what limits which rows change?
2. What happens if you run UPDATE without WHERE?
3. What does DELETE do, and what happens without WHERE?
