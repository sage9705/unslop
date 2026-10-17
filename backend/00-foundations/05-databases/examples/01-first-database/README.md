# First Database

*`00-foundations/05-databases/examples/01-first-database/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Creates a SQLite database, defines the `products` table, inserts seed data, and reads it back. The result is a working `shop.db` with one table and several products.

## Concepts It Demonstrates

- [`04-relational-databases.md`](../../concepts/04-relational-databases.md), tables as grids of rows and columns
- [`05-tables-rows-and-columns.md`](../../concepts/05-tables-rows-and-columns.md), CREATE TABLE and INSERT
- [`08-primary-keys.md`](../../concepts/08-primary-keys.md), id as the primary key
- [`11-inserting-and-reading-data.md`](../../concepts/11-inserting-and-reading-data.md), INSERT and SELECT

## How to Run

```bash
sqlite3 shop.db < schema.sql
sqlite3 shop.db < seed.sql
sqlite3 shop.db "SELECT * FROM products;"
```

Or from Python:

```python
import sqlite3
conn = sqlite3.connect("shop.db")
cur = conn.cursor()
cur.execute("SELECT * FROM products")
for row in cur.fetchall():
    print(row)
conn.close()
```

## Sample Output

```
1|Rice bag|25.50|40
2|Sugar|10.00|30
3|Cooking oil|18.00|15
4|Flour|15.00|22
5|Bread|8.50|12
```

## Try Changing

- Add a sixth product to `seed.sql` and reload.
- Add a `category` column to `schema.sql`, reload, and re-seed.
- Query products where price is less than 15.
