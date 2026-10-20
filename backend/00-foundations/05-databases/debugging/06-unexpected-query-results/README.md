# Debugging: Unexpected Query Results

*`00-foundations/05-databases/debugging/06-unexpected-query-results/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I ran a query and got too many rows, or too few, or the wrong rows. The SQL runs without error, but the answer is wrong."

## Reproduce It

```bash
sqlite3 shop.db "SELECT * FROM orders WHERE customer_id = 1;"
```

You expected one order but got three. Or you expected three but got one.

## Investigate

1. Check the WHERE clause. Missing conditions return too many rows. Too many conditions return too few.
2. Check for NULL values. `WHERE column = NULL` never matches; use `WHERE column IS NULL`.
3. Check joins. An INNER JOIN drops unmatched rows; a LEFT JOIN keeps them. A missing join condition creates a Cartesian product (every row combined with every row).
4. Check ordering. Without ORDER BY, row order is not guaranteed.

## Fix It

1. Add or remove WHERE conditions until the row count matches expectations.
2. Use `IS NULL` instead of `= NULL`.
3. Use the correct join type and add the ON condition.
4. Add ORDER BY if order matters.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Run `SELECT *` without WHERE to see all rows. Then add conditions one at a time and watch the result shrink or grow.

</details>

## Self Check

```bash
sqlite3 shop.db "SELECT * FROM orders WHERE customer_id IS NULL;"
sqlite3 shop.db "SELECT * FROM orders WHERE customer_id = 1 ORDER BY order_date;"
```

The first finds orders with no customer. The second returns one customer's orders in date order.
