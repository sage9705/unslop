# Creating Tables

*`00-foundations/05-databases/examples/02-creating-tables/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Defines the full shop schema: `customers`, `products`, `orders`, and `order_items`. Demonstrates primary keys, foreign keys, NOT NULL, UNIQUE, and CHECK constraints.

## Concepts It Demonstrates

- [`06-database-schema.md`](../../concepts/06-database-schema.md), the schema as blueprint
- [`07-data-types.md`](../../concepts/07-data-types.md), INTEGER, REAL, TEXT types
- [`08-primary-keys.md`](../../concepts/08-primary-keys.md), surrogate keys on every table
- [`09-constraints.md`](../../concepts/09-constraints.md), NOT NULL, UNIQUE, CHECK, FOREIGN KEY

## How to Run

```bash
sqlite3 shop.db < schema.sql
sqlite3 shop.db ".schema"
```

## Sample Output

```sql
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price REAL NOT NULL CHECK (price > 0),
    stock INTEGER NOT NULL CHECK (stock >= 0)
);
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total REAL NOT NULL CHECK (total >= 0),
    order_date TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);
```

## Try Changing

- Add a `created_at` column to `customers`.
- Change `price` from REAL to NUMERIC.
- Add a `CHECK (quantity <= 100)` constraint to `order_items`.
