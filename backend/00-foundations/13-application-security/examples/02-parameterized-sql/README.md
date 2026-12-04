# Example 02: Parameterized SQL

*`00-foundations/13-application-security/examples/02-parameterized-sql/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates locally on an in-memory SQLite database how string-formatted SQL allows `' OR '1'='1` injection, and how `?` placeholders prevent it.

## How to Run

```bash
python database.py
```
