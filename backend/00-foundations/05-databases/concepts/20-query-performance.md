# Query Performance

*`00-foundations/05-databases/concepts/20-query-performance.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A query works, but it is slow. How do you find out why, and how do you fix it?

---

## EXPLAIN QUERY PLAN

SQLite's `EXPLAIN QUERY PLAN` shows how the database will execute a query:

```sql
EXPLAIN QUERY PLAN SELECT * FROM products WHERE name = 'Rice bag';
```

It reports whether the query uses an index (`SEARCH ... USING INDEX`) or scans the whole table (`SCAN TABLE`).

---

## Full Table Scan

A **full table scan** means the database reads every row to find matches. Fine for small tables, disastrous for large ones. If `EXPLAIN QUERY PLAN` shows `SCAN TABLE`, you likely need an index.

---

## Index Usage

If `EXPLAIN QUERY PLAN` shows `SEARCH ... USING INDEX`, the query uses the index and touches only matching rows. That is what you want for frequent queries.

---

## Query Performance Tips

- Index columns in WHERE, JOIN, ORDER BY.
- Avoid `SELECT *` when you only need a few columns.
- Avoid functions on indexed columns in WHERE (they prevent index use).
- Add LIMIT when you only need a few rows.
- Measure before optimizing. A fast query on ten rows may still be fast on ten thousand; do not guess.

---

## Where This Shows Up

The shop's order report slows as orders grow. `EXPLAIN QUERY PLAN` reveals a full table scan on `orders`. Adding an index on `order_date` fixes it. Performance work is measure, change, measure.

---

## Try It

Create a table with several thousand rows. Run `EXPLAIN QUERY PLAN` on a filtered query. Observe `SCAN TABLE`. Add an index. Run it again. Observe `SEARCH ... USING INDEX`.

---

## What You Need to Understand

- `EXPLAIN QUERY PLAN` shows how SQLite executes a query
- `SCAN TABLE` means a full table scan; `SEARCH ... USING INDEX` means index use
- full table scans are slow on large tables
- measure before optimizing; indexes help reads but cost writes

---

## Exercise

Take your shop's slowest query (by customer, by date, or by total). Run `EXPLAIN QUERY PLAN`. Add an index if needed. Run it again and confirm the plan changed from SCAN to SEARCH.

---

## Checkpoint

Explain, in your own words:

1. What does `EXPLAIN QUERY PLAN` show?
2. What is the difference between SCAN TABLE and SEARCH ... USING INDEX?
3. What are three ways to make a query faster?
