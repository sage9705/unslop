# Debugging: Invalid SQL Query

*`00-foundations/05-databases/debugging/03-invalid-sql-query/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I wrote a query and got 'near "from": syntax error.' I cannot tell what is wrong."

## Reproduce It

```bash
sqlite3 shop.db "SELECt * FROM products;"
```

or

```bash
sqlite3 shop.db "SELECT * FROM products WHERE price = ;"
```

The error points near the problem token.

## Investigate

Read the error message. It says "near X: syntax error," where X is where SQLite got confused. Common causes:

- Misspelled keyword: `SELECt`, `FRON`, `WHRE`.
- Missing comma between columns.
- Missing value after `=`.
- Unclosed string or parenthesis.
- `ORDER` before `WHERE` (wrong clause order).

SQL clauses must be in order: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

## Fix It

1. Correct the spelling.
2. Add the missing comma, value, or closing parenthesis.
3. Reorder clauses to the correct sequence.
4. Re-run the query.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Write the query one clause per line. It is easier to spot a misspelling or a misplaced clause.

</details>

## Self Check

```bash
sqlite3 shop.db "SELECT * FROM products WHERE price < 20 ORDER BY name;"
```

Should run without a syntax error.
