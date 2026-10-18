# Exercise: Model Table Relationships

*`00-foundations/05-databases/exercises/05-model-table-relationships/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Model the shop's order system: customers, orders, products, and order_items with foreign keys and a junction table.

## What You Need to Build

Create four tables:

1. `customers(id, name, email UNIQUE NOT NULL)`
2. `products(id, name, price CHECK (price > 0), stock)`
3. `orders(id, customer_id, total, order_date)` with `FOREIGN KEY (customer_id) REFERENCES customers(id)`
4. `order_items(id, order_id, product_id, quantity)` with two foreign keys

Insert at least two customers, three products, two orders, and four order items across both orders.

## Concepts You'll Need

- [`14-table-relationships.md`](../../concepts/14-table-relationships.md)
- [`09-constraints.md`](../../concepts/09-constraints.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM orders;"
sqlite3 shop.db "SELECT COUNT(*) FROM order_items;"
```

Two orders. Four order items.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db "INSERT INTO order_items (order_id, product_id, quantity) VALUES (999, 1, 1);"
```

This should fail with a foreign key error because order 999 does not exist.
