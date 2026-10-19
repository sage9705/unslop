# Debugging: Table or Column Not Found

*`00-foundations/05-databases/debugging/02-table-or-column-not-found/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I ran a query and got 'no such table: products' or 'no such column: price.' The table should be there."

## Reproduce It

```bash
sqlite3 shop.db "SELECT * FROM products;"
```

or

```bash
sqlite3 shop.db "SELECT price FROM products;"
```

The error is `SQLite error: no such table` or `no such column`.

## Investigate

Run `.schema` to see what tables and columns actually exist. Compare names exactly: spelling, underscores, capitalization. A query for `Product` will not find `products`. A query for `unit_price` will not find `price`.

## Fix It

1. Correct the table or column name in your query.
2. Or create the missing table/column with the right schema.
3. Confirm with `.schema` and re-run the query.

<details>
<summary>Hint, if you're genuinely stuck</summary>

SQLite identifiers are case-insensitive for ASCII but spelling must match exactly. `products` is not `product`. `.schema` shows the truth.

</details>

## Self Check

```bash
sqlite3 shop.db ".schema"
sqlite3 shop.db "SELECT * FROM products LIMIT 1;"
```

The schema should list `products`. The query should return a row, not an error.
