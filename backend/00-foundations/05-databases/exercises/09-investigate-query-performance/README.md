# Exercise: Investigate Query Performance

*`00-foundations/05-databases/exercises/09-investigate-query-performance/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice EXPLAIN QUERY PLAN and index-driven optimization.

## What You Need to Build

Starting from your `orders` table with at least several hundred rows:

1. Run `EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;`. Note whether it scans or searches.
2. Create an index on `orders(customer_id)`.
3. Run the same EXPLAIN QUERY PLAN again. Confirm it now uses the index.
4. Time a query before and after the index.
5. Run `EXPLAIN QUERY PLAN` on a query with no WHERE clause. Confirm it still scans.

## Concepts You'll Need

- [`19-indexes.md`](../../concepts/19-indexes.md)
- [`20-query-performance.md`](../../concepts/20-query-performance.md)

## Self Check

```bash
sqlite3 shop.db "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;"
```

Should show `SEARCH ... USING INDEX` after the index is created.

## Verify

Run from inside the folder:

```bash
sqlite3 shop.db ".indices orders"
```

Should list your new index on `customer_id`.
