# SQL Injection

*`00-foundations/13-application-security/concepts/05-sql-injection.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when user input is concatenated directly into a SQL string?

---

## How SQL Injection Happens

Look at this unsafe query:

```python
query = f"SELECT * FROM users WHERE email = '{email}'"
cursor.execute(query)
```

If an attacker sends `email = "' OR '1'='1"`, the query becomes:

```sql
SELECT * FROM users WHERE email = '' OR '1'='1'
```

Because `'1'='1'` is always true, the query returns **every user** in the table! User input escaped out of data and changed the SQL command itself.

---

## The Fix: Parameterized Queries

```python
cursor.execute("SELECT * FROM users WHERE email = ?", (email,))
```

With `?` placeholders, SQLite treats `email` strictly as **data**, never as executable SQL syntax—no matter what quotes or keywords it contains.

*(Note: All demonstrations in this module run strictly against local, intentionally vulnerable test databases you own.)*

---

## Where This Shows Up

In `examples/02-parameterized-sql/database.py` and `debugging/01-sql-injection/`, you will see SQL injection in action locally and fix it with `?` placeholders.

---

## Try It

Run `examples/02-parameterized-sql/database.py` to compare unsafe string formatting vs. a parameterized query.

---

## What You Need to Understand

- SQL injection occurs when untrusted input is interpolated into SQL strings.
- Always use parameterized queries (`?` placeholders) for values, and strict allowlists for dynamic column names (`ORDER BY`).

---

## Checkpoint

1. Why does `f"SELECT ... WHERE email = '{email}'"` allow SQL injection?
2. How do parameterized queries (`?`) prevent SQL injection?
