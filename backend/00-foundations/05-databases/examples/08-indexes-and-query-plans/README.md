# Indexes and Query Plans

*`00-foundations/05-databases/examples/08-indexes-and-query-plans/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates creating indexes and using EXPLAIN QUERY PLAN to confirm a query uses the index instead of scanning the whole table.

## Concepts It Demonstrates

- [`19-indexes.md`](../../concepts/19-indexes.md), CREATE INDEX, read vs write trade-offs
- [`20-query-performance.md`](../../concepts/20-query-performance.md), EXPLAIN QUERY PLAN, SCAN TABLE vs SEARCH USING INDEX

## How to Run

```bash
sqlite3 shop.db < seed.sql
sqlite3 shop.db "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;"
sqlite3 shop.db < create_indexes.sql
sqlite3 shop.db "EXPLAIN QUERY PLAN SELECT * FROM orders WHERE customer_id = 1;"
```

## Sample Output

Before index:
```
SCAN TABLE orders
```
After index:
```
SEARCH TABLE orders USING INDEX idx_orders_customer (customer_id=?)
```

## Try Changing

- Add an index on `order_date`.
- Run `EXPLAIN QUERY PLAN` on a query with no WHERE clause. Confirm it still scans.
- Add LIMIT to a query and confirm it still uses the index.
