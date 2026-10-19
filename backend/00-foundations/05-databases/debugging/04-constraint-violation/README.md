# Debugging: Constraint Violation

*`00-foundations/05-databases/debugging/04-constraint-violation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to insert a product and got 'CHECK constraint failed: products' or 'UNIQUE constraint failed: products.email.'"

## Reproduce It

```bash
sqlite3 shop.db "INSERT INTO products (name, price, stock) VALUES ('Rice', -5.00, 10);"
```

or

```bash
sqlite3 shop.db "INSERT INTO customers (name, email) VALUES ('Alice', 'alice@example.com');"
```

twice. The second insert fails with a UNIQUE violation.

## Investigate

Read the error. `CHECK constraint failed` means a value broke a CHECK rule (negative price, zero stock). `UNIQUE constraint failed` means a duplicate value in a UNIQUE column. `NOT NULL constraint failed` means a required column is missing.

## Fix It

1. Correct the data: make the price positive, use a unique email, provide the required value.
2. Or change the constraint if the rule was wrong (rare; constraints should match business rules).
3. Confirm the insert succeeds with valid data.

<details>
<summary>Hint, if you're genuinely stuck</summary>

The error names the constraint. Read it literally: CHECK means a rule was broken; UNIQUE means a duplicate; NOT NULL means a missing value.

</details>

## Self Check

```bash
sqlite3 shop.db "INSERT INTO products (name, price, stock) VALUES ('Rice', 25.00, 10);"
```

Should succeed. Then try a negative price. Should fail.
