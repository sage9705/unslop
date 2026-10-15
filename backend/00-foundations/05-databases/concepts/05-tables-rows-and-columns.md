# Tables Rows and Columns

*`00-foundations/05-databases/concepts/05-tables-rows-and-columns.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You know a database has tables. How do you actually create one, and what does a row look like?

---

## Creating a Table

You create a table with SQL:

```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    stock INTEGER NOT NULL
);
```

This creates a table named `products` with four columns: `id`, `name`, `price`, and `stock`. Each column has a type and optional constraints.

---

## Rows Are Records

A row is one record. To add a row:

```sql
INSERT INTO products (name, price, stock)
VALUES ('Rice bag', 25.50, 40);
```

The row now exists in the table. You can add as many rows as you need. Each row is independent.

---

## Reading Rows

You read rows with SELECT:

```sql
SELECT * FROM products;
SELECT name, price FROM products WHERE stock > 0;
```

The first reads every column of every row. The second reads only `name` and `price`, and only rows where `stock` is greater than zero.

---

## Columns Have Types

Every column has a type that restricts what it can hold:

- `INTEGER`: whole numbers
- `REAL`: floating-point numbers
- `TEXT`: strings
- `BLOB`: binary data
- `NUMERIC`: integers or floats

SQLite is flexible with types, but declaring them documents intent and helps other database engines enforce rules.

---

## Where This Shows Up

The shop's `products` table holds one row per product. The `customers` table holds one row per customer. A row is the unit of data: you insert rows, read rows, update rows, and delete rows.

---

## Try It

Create the `products` table above. Insert three products. Read them all with `SELECT *`. Read only names and prices. Read only products in stock. Notice each query returns a different shape of data.

---

## What You Need to Understand

- CREATE TABLE defines a table's name, columns, and types
- INSERT adds one row to a table
- SELECT reads rows, optionally filtering which columns and which rows
- every column has a type; every row is one record

---

## Exercise

Create a `customers` table with columns `id`, `name`, `email`, and `created_at`. Insert three customers. Write a SELECT that returns only names and emails. Write a SELECT that returns customers whose email contains "example.com".

---

## Checkpoint

Explain, in your own words:

1. What does CREATE TABLE do?
2. What is a row, and how do you add one?
3. What does SELECT * return versus SELECT with specific columns?
