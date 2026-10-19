# Exercise: Aggregate Data

*`00-foundations/05-databases/exercises/07-aggregate-data/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice aggregation: COUNT, SUM, AVG, MIN, MAX, GROUP BY, and HAVING.

## What You Need to Build

Starting from your orders and order_items:

1. Count total orders.
2. Sum total sales across all orders.
3. Average order total.
4. Total sales per customer (GROUP BY customer_id).
5. Customers with more than one order (GROUP BY + HAVING).
6. Most expensive product (MAX price).
7. Products with stock below 10 (COUNT per product where stock < 10).

## Concepts You'll Need

- [`16-aggregation-and-grouping.md`](../../concepts/16-aggregation-and-grouping.md)
- [`13-filtering-and-sorting.md`](../../concepts/13-filtering-and-sorting.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM orders;"
```

Should equal your number of orders.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db "SELECT customer_id, SUM(total) FROM orders GROUP BY customer_id HAVING SUM(total) > 50;"
```

Should return customers whose total spending exceeds 50.
