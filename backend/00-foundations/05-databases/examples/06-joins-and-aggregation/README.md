# Joins and Aggregation

*`00-foundations/05-databases/examples/06-joins-and-aggregation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates INNER JOIN and LEFT JOIN across customers, orders, and order_items, plus GROUP BY aggregation with COUNT, SUM, and HAVING.

## Concepts It Demonstrates

- [`15-joins.md`](../../concepts/15-joins.md), INNER JOIN and LEFT JOIN
- [`16-aggregation-and-grouping.md`](../../concepts/16-aggregation-and-grouping.md), aggregate functions, GROUP BY, HAVING

## How to Run

```bash
sqlite3 shop.db < seed.sql
sqlite3 shop.db < queries.sql
```

## Sample Output

```
1|Alice|2|75.50
2|Bob|1|18.00
3|Carol|0|NULL

Rice bag: 3 sold
Sugar: 2 sold
```

## Try Changing

- Change INNER JOIN to LEFT JOIN and notice customers with no orders now appear.
- Change HAVING COUNT(*) > 1 to HAVING COUNT(*) > 0.
- Add an AVG(total) to the aggregation query.
