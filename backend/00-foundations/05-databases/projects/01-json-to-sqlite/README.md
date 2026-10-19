# Project: JSON to SQLite

*`00-foundations/05-databases/projects/01-json-to-sqlite/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

The shop has its catalog in a JSON file. Import it into a SQLite database so it can be queried with SQL.

## What You Need to Build

1. Read `catalog.json` with Python's `json` module.
2. Create a SQLite database with a `products` table.
3. Insert every product from the JSON into the database.
4. Add constraints: NOT NULL on name, CHECK (price > 0).
5. Add an index on the column you query most.
6. Write a Python function to query products by name or price range.

## Concepts You'll Need

- [`03-files-and-data/08-json.md`](../../../03-files-and-data/concepts/08-json.md), reading JSON
- [`06-database-schema.md`](../../concepts/06-database-schema.md), designing the schema
- [`09-constraints.md`](../../concepts/09-constraints.md), NOT NULL and CHECK
- [`19-indexes.md`](../../concepts/19-indexes.md), adding an index
- [`21-using-databases-with-python.md`](../../concepts/21-using-databases-with-python.md), sqlite3 from Python

## How to Run

```bash
python import_catalog.py
python query_products.py
```

## Verify

- Run `sqlite3 shop.db "SELECT COUNT(*) FROM products;"`. Count should match the number of products in the JSON.
- Run `sqlite3 shop.db ".schema products"`. Constraints should be present.
- Run `sqlite3 shop.db ".indices products"`. Your index should be listed.
