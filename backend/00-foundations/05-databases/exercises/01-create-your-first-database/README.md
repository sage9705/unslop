# Exercise: Create Your First Database

*`00-foundations/05-databases/exercises/01-create-your-first-database/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Create your first SQLite database. Define one table, insert seed data, and read it back.

## What You Need to Build

In a new folder:

1. Create `schema.sql` with a `products` table: `id INTEGER PRIMARY KEY`, `name TEXT NOT NULL`, `price REAL NOT NULL CHECK (price > 0)`, `stock INTEGER NOT NULL CHECK (stock >= 0)`.
2. Create `seed.sql` with at least five products inserted.
3. Run both files against a new `shop.db`.
4. Read all products with `SELECT * FROM products`.

## Concepts You'll Need

- [`04-relational-databases.md`](../../concepts/04-relational-databases.md)
- [`05-tables-rows-and-columns.md`](../../concepts/05-tables-rows-and-columns.md)
- [`08-primary-keys.md`](../../concepts/08-primary-keys.md)
- [`09-constraints.md`](../../concepts/09-constraints.md)
- [`11-inserting-and-reading-data.md`](../../concepts/11-inserting-and-reading-data.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM products;"
sqlite3 shop.db ".schema products"
```

The count should be at least 5. The schema should show all four columns with constraints.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db "SELECT * FROM products WHERE price > 20;"
sqlite3 shop.db "SELECT * FROM products WHERE stock < 20;"
```

Each query should return the correct subset of products.
