# Indexes

*`00-foundations/05-databases/concepts/19-indexes.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Queries are slow on large tables. How do you make them fast?

---

## What an Index Is

An **index** is a separate data structure the database maintains, sorted by one or more columns. It lets the database find rows without scanning the whole table. Think of a book's index: you look up a topic, go straight to the page, instead of reading every page.

---

## Creating an Index

```sql
CREATE INDEX idx_products_name ON products(name);
```

Now queries filtering or sorting by `name` are fast. The database keeps the index updated automatically when you insert, update, or delete.

---

## Indexes Speed Reads, Slow Writes

Every index makes SELECT faster but INSERT, UPDATE, and DELETE slower, because the database must update the index too. Indexes also take disk space. Add indexes for columns you query often, not for every column.

---

## Where to Index

Index columns used in:
- WHERE clauses
- JOIN conditions
- ORDER BY clauses

Do not index columns you never filter or sort by.

---

## Where This Shows Up

The shop queries `orders` by `customer_id` constantly. Without an index, every such query scans every order. With an index on `customer_id`, the database finds that customer's orders instantly.

---

## Try It

Create a table with ten thousand rows. Time a query that filters by a column. Create an index on that column. Time the same query again. Notice the difference.

---

## What You Need to Understand

- an index is a sorted structure on one or more columns
- indexes make SELECT faster; they slow INSERT, UPDATE, DELETE
- index columns used in WHERE, JOIN, and ORDER BY
- indexes are automatic: the database maintains them

---

## Exercise

For your shop schema, decide which columns need indexes: customer_id on orders, product_id on order_items, order_date on orders. Create the indexes and explain each choice.

---

## Checkpoint

Explain, in your own words:

1. What is an index?
2. Why do indexes slow down writes?
3. Which columns should you index?
