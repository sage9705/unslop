# Introduction to SQL

*`00-foundations/05-databases/concepts/10-introduction-to-sql.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

SQL is the language of databases. What is it, and how do you use it?

---

## What SQL Is

**SQL** (Structured Query Language) is the standard language for talking to relational databases. You write statements, and the database engine carries them out. SQL is declarative: you say what you want, not how to get it.

---

## SQL Statements vs Queries

A **statement** is any SQL command: CREATE TABLE, INSERT, SELECT, UPDATE, DELETE. A **query** is specifically a statement that reads data: SELECT. Not every statement is a query, but every query is a statement.

---

## The Four Core Operations

| Operation | SQL | Purpose |
|---|---|---|
| Create | CREATE TABLE, INSERT | make tables and rows |
| Read | SELECT | retrieve data |
| Update | UPDATE | change existing data |
| Delete | DELETE | remove data |

These are sometimes called CRUD: Create, Read, Update, Delete.

---

## SQL Is Declarative

You write:

```sql
SELECT name FROM products WHERE price < 10;
```

You do not say "open the file, scan each line, check the price." You say what you want: names of cheap products. The database figures out how.

---

## Where This Shows Up

Every application that uses a database sends SQL. Your Python code constructs SQL strings, sends them to sqlite3, and reads the results. You cannot use a database without SQL.

---

## Try It

Use the sqlite3 command-line tool or Python. Create a table, insert a row, read it, update it, delete it. Run each statement and observe the result.

---

## What You Need to Understand

- SQL is the standard language for relational databases
- SQL is declarative: you say what you want
- a statement is any SQL command; a query reads data
- CREATE, INSERT, SELECT, UPDATE, DELETE are the four core operations

---

## Exercise

Write the SQL to: create a `products` table; insert three products; read all products; update one product's price; delete one product. Run each statement and confirm the result.

---

## Checkpoint

Explain, in your own words:

1. What is SQL, and is it declarative or imperative?
2. What is the difference between a statement and a query?
3. What are the four core SQL operations?
