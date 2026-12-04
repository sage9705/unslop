# Exercise 02: Investigate SQL Injection

*`00-foundations/13-application-security/exercises/02-investigate-sql-injection/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Understand how string-concatenated SQL can be manipulated on a local test database.

## What You Need to Do

1. Run `examples/02-parameterized-sql/database.py` locally.
2. Write down the exact SQL string generated when `email = "' OR '1'='1"` is passed to `unsafe_find_user`.
3. Explain why `safe_find_user` returns `[]` for the exact same input.
