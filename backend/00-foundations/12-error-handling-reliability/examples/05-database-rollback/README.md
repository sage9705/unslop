# Example 05: Database Rollback

*`00-foundations/12-error-handling-reliability/examples/05-database-rollback/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates a multi-step SQLite transaction where step 1 succeeds and step 2 deliberately fails—showing how `with conn:` rolls back step 1 so balances stay consistent.

## How to Run

```bash
python main.py
```
