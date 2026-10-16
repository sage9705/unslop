# Inserting and Reading Data

*`00-foundations/05-databases/concepts/11-inserting-and-reading-data.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You have a table. How do you put data in and get it out?

---

## Inserting Data

Use INSERT to add rows:

```sql
INSERT INTO products (name, price, stock)
VALUES ('Rice bag', 25.50, 40);
```

You name the columns and provide values. Columns not listed get their default value, or NULL if they allow it. With `id INTEGER PRIMARY KEY`, the id is assigned automatically.

You can insert multiple rows at once:

```sql
INSERT INTO products (name, price, stock) VALUES
('Sugar', 10.00, 30),
('Cooking oil', 18.00, 15),
('Flour', 15.00, 22);
```

---

## Reading Data

Use SELECT to read rows:

```sql
SELECT * FROM products;
SELECT name, price FROM products;
SELECT * FROM products WHERE stock > 0;
```

`*` means every column. Name specific columns to read only what you need. WHERE filters rows.

---

## Reading One Row

```sql
SELECT * FROM products WHERE id = 1;
```

The primary key makes this fast and exact. One row, or none.

---

## Where This Shows Up

Your application inserts a new product when the shop buys stock. It reads products to show the catalog. It reads one product to show a product page. INSERT and SELECT are the most common operations.

---

## Try It

Create the `products` table. Insert five products. Read all of them. Read only names and prices. Read only products with stock greater than ten. Read one product by id.

---

## What You Need to Understand

- INSERT adds rows; name columns and provide values
- SELECT reads rows; `*` means every column
- WHERE filters which rows are returned
- the primary key lets you read one exact row quickly

---

## Exercise

Create an `orders` table with `id`, `customer_id`, `total`, and `order_date`. Insert five orders. Write SELECT statements to: read all orders, read only totals, read orders over $50, read one order by id.

---

## Checkpoint

Explain, in your own words:

1. What does INSERT do, and how do you specify columns?
2. What does SELECT * return?
3. How does WHERE change what SELECT returns?
