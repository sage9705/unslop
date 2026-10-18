# Exercise: Basic CRUD Operations

*`00-foundations/05-databases/exercises/03-basic-crud-operations/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice all four CRUD operations: create, read, update, delete. Each operation should target exactly one row.

## What You Need to Build

Starting from your `products` table:

1. INSERT one new product. Confirm it appears.
2. READ one product by id. Confirm the fields match.
3. UPDATE one product's price. Confirm only that row changed.
4. DELETE one product. Confirm it is gone and others remain.

## Concepts You'll Need

- [`11-inserting-and-reading-data.md`](../../concepts/11-inserting-and-reading-data.md)
- [`12-updating-and-deleting-data.md`](../../concepts/12-updating-and-deleting-data.md)

## Self Check

```bash
sqlite3 shop.db "SELECT COUNT(*) FROM products;"
```

Count should be: original count + 1 (insert) - 1 (delete) = original count.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db "SELECT * FROM products WHERE id = <the updated product id>;"
```

The price should reflect your update. All other products should be unchanged.
