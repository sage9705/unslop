# Exercise: Data Validation and Constraints

*`00-foundations/05-databases/exercises/04-data-validation-and-constraints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice constraints by inserting bad data and confirming the database rejects it.

## What You Need to Build

Starting from your `products` table:

1. Try inserting a product with a negative price. Confirm it is rejected.
2. Try inserting a product with no name. Confirm it is rejected.
3. Try inserting a product with a duplicate id. Confirm it is rejected.
4. Try inserting a valid product. Confirm it succeeds.
5. Add a UNIQUE constraint on `name`. Try inserting a duplicate name. Confirm it is rejected.

## Concepts You'll Need

- [`09-constraints.md`](../../concepts/09-constraints.md)
- [`08-primary-keys.md`](../../concepts/08-primary-keys.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM products WHERE price < 0;"
```

Should return 0. No negative prices exist.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db ".schema products"
```

The schema should show NOT NULL, UNIQUE, and CHECK constraints on the appropriate columns.
