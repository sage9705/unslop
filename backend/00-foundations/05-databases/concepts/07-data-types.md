# Data Types

*`00-foundations/05-databases/concepts/07-data-types.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Every column has a type. Why does the type matter?

---

## Types Restrict What Data Can Hold

A column's type tells the database what kind of value belongs there. `INTEGER` holds whole numbers. `REAL` holds decimals. `TEXT` holds strings. If you try to insert text into an INTEGER column, the database may reject it or store it poorly.

Types matter because they catch mistakes. A price should never be text. A quantity should never be negative. Types enforce these rules at the storage level.

---

## SQLite Type Affinity

SQLite uses **type affinity**, not strict typing. A column declared `INTEGER` will still let you insert text, though SQLite prefers integers. Other databases like PostgreSQL are strict. The lesson is the same: declare types to document intent, and validate data in your application regardless.

---

## Common Types

| Type | Holds | Example |
|---|---|---|
| INTEGER | whole number | 42 |
| REAL | decimal | 25.50 |
| TEXT | string | "Rice bag" |
| BLOB | binary data | an image |
| NUMERIC | integer or float | either |

---

## Dates and Times

SQLite has no dedicated date type. Store dates as TEXT in ISO 8601 format (`2026-11-09`) or as INTEGER Unix timestamps. SQLite's date functions work with both. Choose one convention and use it everywhere.

---

## Where This Shows Up

The `products.price` column is REAL because prices have cents. The `products.stock` column is INTEGER because you cannot have half a box. The `customers.email` column is TEXT. Choosing the wrong type, storing prices as TEXT for example, breaks math and sorting.

---

## Try It

Create a table with an INTEGER column and a TEXT column. Insert the right types. Then try inserting text into the INTEGER column. Notice what SQLite does. Then try inserting a number into the TEXT column.

---

## What You Need to Understand

- every column has a type that documents intent and constrains values
- SQLite uses type affinity; other databases are stricter
- INTEGER, REAL, TEXT, BLOB, NUMERIC are the common types
- dates are stored as TEXT or INTEGER, with one convention used everywhere

---

## Exercise

For the shop's tables, assign a type to every column: id, name, price, stock, email, created_at, quantity, total. Explain why each type is right.

---

## Checkpoint

Explain, in your own words:

1. Why does every column have a type?
2. What is type affinity, and how is SQLite different from strict databases?
3. How should dates be stored in SQLite?
