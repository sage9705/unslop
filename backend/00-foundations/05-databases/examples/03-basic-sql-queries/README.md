# Basic SQL Queries

*`00-foundations/05-databases/examples/03-basic-sql-queries/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates SELECT, WHERE, ORDER BY, LIMIT, INSERT, UPDATE, and DELETE on the shop database.

## Concepts It Demonstrates

- [`10-introduction-to-sql.md`](../../concepts/10-introduction-to-sql.md), SQL as declarative language
- [`11-inserting-and-reading-data.md`](../../concepts/11-inserting-and-reading-data.md), INSERT and SELECT
- [`12-updating-and-deleting-data.md`](../../concepts/12-updating-and-deleting-data.md), UPDATE and DELETE with WHERE
- [`13-filtering-and-sorting.md`](../../concepts/13-filtering-and-sorting.md), WHERE, ORDER BY, LIMIT

## How to Run

```bash
sqlite3 shop.db < seed.sql
sqlite3 shop.db < queries.sql
```

## Sample Output

```
1|Alice|alice@example.com
2|Bob|bob@example.com
3|Carol|carol@example.com

1|Rice bag|25.50
2|Sugar|10.00

Updated 1 row.
Deleted 1 row.
```

## Try Changing

- Change `ORDER BY price DESC` to `ORDER BY price ASC`.
- Change `LIMIT 5` to `LIMIT 2`.
- Add a WHERE clause to filter by date range.
