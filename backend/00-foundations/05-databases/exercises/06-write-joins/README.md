# Exercise: Write Joins

*`00-foundations/05-databases/exercises/06-write-joins/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice INNER JOIN and LEFT JOIN across customers, orders, and order_items.

## What You Need to Build

Starting from your related tables:

1. INNER JOIN orders and customers: list each order with the customer's name.
2. INNER JOIN order_items and products: list each item with the product name.
3. LEFT JOIN customers to orders: list every customer, including those with no orders, showing their order count.
4. Join all four tables: list each order item with customer name, product name, and quantity.

## Concepts You'll Need

- [`15-joins.md`](../../concepts/15-joins.md)
- [`16-aggregation-and-grouping.md`](../../concepts/16-aggregation-and-grouping.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM orders o INNER JOIN customers c ON o.customer_id = c.id;"
```

Should equal the number of orders that have a matching customer.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db "SELECT c.name, COUNT(o.id) FROM customers c LEFT JOIN orders o ON c.id = o.customer_id GROUP BY c.id;"
```

Every customer should appear, even those with zero orders.
