# Exercise: Design a Table

*`00-foundations/05-databases/exercises/02-design-a-table/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Design a table for the shop's deliveries. Choose columns, types, and constraints deliberately.

## What You Need to Build

Create a `deliveries` table with these columns:

- `id INTEGER PRIMARY KEY`
- `supplier TEXT NOT NULL`
- `delivery_date TEXT NOT NULL` (ISO 8601)
- `total REAL NOT NULL CHECK (total > 0)`
- `paid INTEGER NOT NULL CHECK (paid IN (0, 1))`

Insert at least five deliveries. Write queries to: list unpaid deliveries, list deliveries after a given date, find the largest delivery total.

## Concepts You'll Need

- [`07-data-types.md`](../../concepts/07-data-types.md)
- [`08-primary-keys.md`](../../concepts/08-primary-keys.md)
- [`09-constraints.md`](../../concepts/09-constraints.md)
- [`13-filtering-and-sorting.md`](../../concepts/13-filtering-and-sorting.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM deliveries;"
sqlite3 shop.db "SELECT COUNT(*) FROM deliveries WHERE paid = 0;"
```

Five deliveries. The unpaid count should match your seed data.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db ".schema deliveries"
sqlite3 shop.db "SELECT MAX(total) FROM deliveries;"
```

The schema should show all columns and constraints. The MAX query should return the largest total.
