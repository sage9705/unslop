# Joins

*`00-foundations/05-databases/concepts/15-joins.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Data lives in separate tables. How do you read it together?

---

## What a Join Does

A **JOIN** combines rows from two tables based on a related column. Without joins, you can only read one table at a time. With joins, you can read an order and its customer in one result.

---

## INNER JOIN

Returns only rows that match in both tables:

```sql
SELECT orders.id, customers.name, orders.total
FROM orders
INNER JOIN customers ON orders.customer_id = customers.id;
```

An order with no matching customer is excluded. A customer with no orders is excluded.

---

## LEFT JOIN

Returns every row from the left table, and matching rows from the right. Missing right-side values are NULL:

```sql
SELECT customers.name, orders.total
FROM customers
LEFT JOIN orders ON customers.id = orders.customer_id;
```

Every customer appears, even those with no orders.

---

## RIGHT JOIN

Returns every row from the right table, and matching rows from the left. SQLite does not support RIGHT JOIN; flip the tables and use LEFT JOIN instead.

---

## Joining Three Tables

```sql
SELECT orders.id, customers.name, products.name, order_items.quantity
FROM order_items
INNER JOIN orders ON order_items.order_id = orders.id
INNER JOIN customers ON orders.customer_id = customers.id
INNER JOIN products ON order_items.product_id = products.id;
```

Joins chain. Each join adds another table.

---

## Where This Shows Up

The shop owner wants "every order with the customer's name and the product names." That is joins. Reports, dashboards, and APIs all combine tables with joins.

---

## Try It

Create `customers`, `orders`, and `order_items`. Insert data. Write an INNER JOIN to list orders with customer names. Write a LEFT JOIN to list all customers with their orders (including customers with none).

---

## What You Need to Understand

- a JOIN combines rows from two tables on a related column
- INNER JOIN returns only matching rows from both tables
- LEFT JOIN returns every left-table row, with NULL for missing right-table rows
- joins chain to combine more than two tables

---

## Exercise

Write SQL to: list every order with its customer's name; list every order item with its product name and quantity; list every customer with their order count, including customers with zero orders.

---

## Checkpoint

Explain, in your own words:

1. What does a JOIN do?
2. What is the difference between INNER JOIN and LEFT JOIN?
3. How do you join more than two tables?
