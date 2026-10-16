# Primary Keys

*`00-foundations/05-databases/concepts/08-primary-keys.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Every table needs a primary key. What is it, and why is it required?

---

## What a Primary Key Is

A **primary key** is a column (or set of columns) that uniquely identifies every row in a table. No two rows can have the same primary key. Every row must have one.

In SQL:

```sql
id INTEGER PRIMARY KEY
```

The database guarantees uniqueness. If you try to insert a row with an existing id, the insert fails.

---

## Why Every Table Needs One

Without a primary key, you cannot reliably refer to a specific row. You cannot say "update product 42" because there might be many products with the same name. The primary key is the handle you grab when you want one exact row.

Primary keys also make joins fast. Foreign keys point to primary keys. Indexes often start with the primary key.

---

## Auto-Incrementing IDs

Use `INTEGER PRIMARY KEY` and let the database assign ids automatically. In SQLite, a column declared `INTEGER PRIMARY KEY` is an alias for the internal rowid and auto-increments. You do not insert the id; the database assigns it.

```sql
INSERT INTO products (name, price) VALUES ('Rice bag', 25.50);
-- id is 1 automatically
```

---

## Natural vs Surrogate Keys

A **natural key** is a value already in the data: an email, a SKU, a product code. A **surrogate key** is an id created only to identify the row. Prefer surrogate keys. Natural keys can change (an email can change), and changing a primary key breaks every reference to it.

---

## Where This Shows Up

Every row in `products` has an id. Every order references a customer by id. Every order item references an order by id and a product by id. Primary keys are the glue that holds the database together.

---

## Try It

Create a table with `id INTEGER PRIMARY KEY`. Insert three rows without specifying id. Query `SELECT id FROM products` to see the assigned ids. Try inserting a row with an id that already exists. Notice the error.

---

## What You Need to Understand

- a primary key uniquely identifies every row in a table
- no two rows share a primary key; every row has one
- primary keys let you refer to one exact row
- prefer surrogate keys over natural keys
- foreign keys point to primary keys

---

## Exercise

For each table in your shop schema, identify the primary key. For `products`, is it `id` or `sku`? Why? What breaks if two products share the same id?

---

## Checkpoint

Explain, in your own words:

1. What is a primary key?
2. Why does every table need one?
3. What is the difference between a natural key and a surrogate key, and which should you prefer?
