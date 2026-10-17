# Using Databases with Python

*`00-foundations/05-databases/concepts/21-using-databases-with-python.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your Python program needs to read and write a database. How do you do it safely?

---

## The sqlite3 Module

Python's built-in `sqlite3` module connects Python to SQLite:

```python
import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()
cur.execute("SELECT * FROM products WHERE id = ?", (1,))
row = cur.fetchone()
conn.close()
```

`connect` opens (or creates) the database file. `cursor` lets you run statements. `execute` runs SQL with parameters. `fetchone` reads one row; `fetchall` reads all. `close` closes the connection.

---

## Parameterized Queries

Never build SQL with string formatting:

```python
# DANGEROUS: SQL injection
cur.execute(f"SELECT * FROM products WHERE name = '{name}'")
```

Use placeholders instead:

```python
cur.execute("SELECT * FROM products WHERE name = ?", (name,))
```

The database escapes the value. Parameters prevent SQL injection and handle quotes correctly.

---

## Committing Writes

SQLite does not save changes until you commit:

```python
cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Rice", 5.0))
conn.commit()
```

Without `commit`, changes are rolled back when the connection closes.

---

## Using Context Managers

`with conn:` automatically commits on success and rolls back on exception:

```python
with conn:
    cur.execute("INSERT INTO products (name, price) VALUES (?, ?)", ("Rice", 5.0))
```

This is the safest pattern for writes.

---

## Where This Shows Up

Your shop application reads the catalog with sqlite3, inserts orders, and updates stock. Every database interaction goes through a connection, a cursor, parameterized queries, and commits.

---

## Try It

Write a Python script that connects to `shop.db`, inserts a product with a parameterized query, reads it back, and closes the connection. Run it and confirm the row exists.

---

## What You Need to Understand

- sqlite3.connect opens a database file
- cursor.execute runs SQL with parameters
- use `?` placeholders, never string formatting
- call conn.commit() to save writes; or use `with conn:`
- close the connection when done

---

## Exercise

Write a Python function `add_product(name, price, stock)` that inserts a product using sqlite3 and parameterized queries. Write a function `get_product(id)` that returns one product. Test both.

---

## Checkpoint

Explain, in your own words:

1. How do you connect to a SQLite database from Python?
2. Why use parameterized queries instead of string formatting?
3. When must you call conn.commit()?
