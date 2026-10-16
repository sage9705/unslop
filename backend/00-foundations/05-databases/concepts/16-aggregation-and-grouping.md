# Aggregation and Grouping

*`00-foundations/05-databases/concepts/16-aggregation-and-grouping.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You want totals, counts, and averages. How do you summarize data instead of listing every row?

---

## Aggregate Functions

Aggregate functions combine many rows into one value:

| Function | Meaning |
|---|---|
| COUNT(*) | number of rows |
| SUM(column) | total of a numeric column |
| AVG(column) | average of a numeric column |
| MIN(column) | smallest value |
| MAX(column) | largest value |

```sql
SELECT COUNT(*) FROM products;
SELECT SUM(total) FROM orders;
SELECT AVG(price) FROM products;
```

---

## GROUP BY

GROUP BY groups rows by one or more columns, then applies the aggregate to each group:

```sql
SELECT customer_id, COUNT(*), SUM(total)
FROM orders
GROUP BY customer_id;
```

This returns one row per customer: how many orders they placed and how much they spent.

---

## HAVING

HAVING filters groups, just as WHERE filters rows:

```sql
SELECT customer_id, COUNT(*)
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 1;
```

Only customers with more than one order appear.

---

## WHERE vs HAVING

WHERE filters rows before grouping. HAVING filters groups after aggregation. Use WHERE for row conditions; use HAVING for aggregate conditions.

```sql
SELECT customer_id, SUM(total)
FROM orders
WHERE order_date >= '2026-01-01'
GROUP BY customer_id
HAVING SUM(total) > 100;
```

---

## Where This Shows Up

The shop owner wants "total sales per customer," "most popular product," and "average order size." These are all aggregation queries. Business reports are built from GROUP BY.

---

## Try It

Create `orders` with several rows per customer. Write queries to: count orders per customer, sum total per customer, average order total, customers with more than two orders.

---

## What You Need to Understand

- aggregate functions combine many rows into one value: COUNT, SUM, AVG, MIN, MAX
- GROUP BY groups rows and applies aggregates per group
- HAVING filters groups; WHERE filters rows
- WHERE comes before GROUP BY; HAVING comes after

---

## Exercise

Write SQL to: count products per category, sum stock value per category, find the average price per category, find categories with more than three products.

---

## Checkpoint

Explain, in your own words:

1. What does an aggregate function do? Name four.
2. What does GROUP BY do?
3. What is the difference between WHERE and HAVING?
