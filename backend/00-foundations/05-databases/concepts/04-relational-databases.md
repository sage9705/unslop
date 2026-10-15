# Relational Databases

*`00-foundations/05-databases/concepts/04-relational-databases.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What makes a database "relational"?

---

## Tables and Relations

A **relational database** stores data in tables. A table is a grid of rows and columns, like a spreadsheet. Each table represents one kind of thing: `products`, `customers`, `orders`.

The word "relational" comes from **relations**, the mathematical name for tables. Tables relate to each other through shared values: an order row holds a `customer_id` that matches a row in the `customers` table. That shared value is the relationship.

---

## Rows and Columns

- A **column** is a named field with a type: `name TEXT`, `price REAL`, `in_stock INTEGER`.
- A **row** is one record: one product, one customer, one order.
- A **cell** is the intersection of one row and one column, holding a single value.

---

## The Relational Model

In the relational model:

- Every table has a name.
- Every column has a name and a type.
- Every row is unique.
- The order of rows and columns does not matter.
- You access data by its content, not its position.

This last point matters. You do not say "give me row 42." You say "give me the product where `id` equals 42."

---

## Where This Shows Up

The shop's data naturally splits into tables: products, customers, orders, order items, deliveries. Each table holds one kind of thing. Relationships connect them: a customer has many orders, an order has many items, an item refers to one product.

---

## Try It

Create a database with two tables: `products(id, name, price)` and `customers(id, name, email)`. Insert one row into each. Query `products` where `id = 1`. Notice you ask by content, not by position.

---

## What You Need to Understand

- a relational database stores data in tables of rows and columns
- "relational" means tables relate to each other through shared values
- a row is one record; a column is one field with a type
- you access data by content, not by position

---

## Exercise

List the tables the shop needs. For each table, name three columns it would have. Then draw lines between tables that relate: which table refers to which, and through what column?

---

## Checkpoint

Explain, in your own words:

1. What is a relational database?
2. What is the difference between a row and a column?
3. Why do you access data by content rather than position?
