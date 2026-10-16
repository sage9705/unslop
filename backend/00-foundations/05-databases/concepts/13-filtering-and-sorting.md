# Filtering and Sorting

*`00-foundations/05-databases/concepts/13-filtering-and-sorting.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You have thousands of rows. How do you find the ones you need, in the order you want?

---

## Filtering with WHERE

WHERE selects only rows that meet a condition:

```sql
SELECT * FROM products WHERE price < 10;
SELECT * FROM products WHERE stock = 0;
SELECT * FROM products WHERE name LIKE 'Rice%';
```

Comparison operators: `=`, `<>`, `<`, `>`, `<=`, `>=`. `LIKE` does pattern matching with `%` as a wildcard.

---

## Combining Conditions

Use AND and OR:

```sql
SELECT * FROM products WHERE price < 10 AND stock > 0;
SELECT * FROM products WHERE category = 'grains' OR category = 'oils';
```

Use parentheses to control evaluation order:

```sql
SELECT * FROM products WHERE (category = 'grains' OR category = 'oils') AND price < 10;
```

---

## Sorting with ORDER BY

ORDER BY arranges results:

```sql
SELECT * FROM products ORDER BY price DESC;
SELECT * FROM products ORDER BY name ASC;
```

`DESC` is descending (highest first). `ASC` is ascending (lowest first, the default).

---

## Combining WHERE and ORDER BY

Filter first, then sort:

```sql
SELECT name, price FROM products WHERE stock > 0 ORDER BY price DESC;
```

---

## LIMIT

LIMIT restricts how many rows are returned:

```sql
SELECT * FROM products ORDER BY price DESC LIMIT 5;
```

Useful for "top N" lists and for previewing data.

---

## Where This Shows Up

The shop owner wants "products under $20 in stock," ordered by price, top ten first. That is WHERE, ORDER BY, and LIMIT working together. Filtering and sorting are how humans get useful answers from a database.

---

## Try It

Create a table with ten products of various prices and stock levels. Write queries to: filter by price range, filter by stock, sort by name ascending, sort by price descending, return the top five most expensive.

---

## What You Need to Understand

- WHERE filters rows by condition
- AND and OR combine conditions; parentheses control order
- ORDER BY sorts results, ASC or DESC
- WHERE and ORDER BY combine freely
- LIMIT restricts how many rows are returned

---

## Exercise

Create an `orders` table with `id`, `customer_id`, `total`, and `order_date`. Insert ten orders. Write queries to: orders over $100, orders in the last month, orders sorted by total descending, the three most expensive orders.

---

## Checkpoint

Explain, in your own words:

1. What does WHERE do?
2. What is the difference between AND and OR?
3. What does ORDER BY do, and what are ASC and DESC?
4. What does LIMIT do?
