# 05 - Databases

*`00-foundations/05-databases/`, part of [Unslop](https://github.com/sage9705/unslop): don't be a vibe coder forever.*

## Overview

This section teaches your programs to remember at scale.

In `03-files-and-data`, you learned to save data to plain files. Files work for a single shop catalog, but they break down fast when data grows, when many programs read and write at once, or when you need to find one record among a hundred thousand. Databases solve those problems.

Here you will build a relational database from scratch with SQLite. You will design tables, define schemas, insert and read data, model relationships, write joins, aggregate results, handle transactions, and query from Python. Everything is built on the shop you already know: catalog, sales, customers, deliveries.

---

## Why This Matters

Almost every real application stores data in a database. A web server forgets every request the moment it finishes. What the business runs on is the data sitting behind it. If you cannot model data well, you cannot build reliable software.

Databases force you to be explicit. You must name every column, choose every type, declare every relationship. That discipline is the difference between data you can trust and data that quietly corrupts your application.

---

## What You'll Learn

| Area | Topics |
|---|---|
| **Foundations** | why databases exist, files vs databases, relational databases, tables rows columns |
| **Schema & Types** | database schema, data types, primary keys, constraints |
| **SQL** | introduction to SQL, inserting and reading, updating and deleting, filtering and sorting |
| **Relationships** | table relationships, joins, aggregation and grouping, normalization |
| **Safety & Performance** | transactions, indexes, query performance, using databases with Python |

---

## Learning Path

```mermaid
flowchart TD
    A[Why Databases Exist] --> B[Files vs Databases]
    B --> C[What Is a Database]
    C --> D[Relational Databases]
    D --> E[Tables Rows Columns]
    E --> F[Database Schema]
    F --> G[Data Types]
    G --> H[Primary Keys]
    H --> I[Constraints]
    I --> J[Introduction to SQL]
    J --> K[Inserting and Reading Data]
    K --> L[Updating and Deleting Data]
    L --> M[Filtering and Sorting]
    M --> N[Table Relationships]
    N --> O[Joins]
    O --> P[Aggregation and Grouping]
    P --> Q[Database Normalization]
    Q --> R[Transactions]
    R --> S[Indexes]
    S --> T[Query Performance]
    T --> U[Using Databases with Python]
```

Each concept builds on the one before it. You need tables before relationships, relationships before joins, and joins before aggregation.

---

## Where This Fits

`05-databases/` follows `04-git/` inside `00-foundations/`. It draws on earlier sections. From `01-programming`, it assumes functions, dictionaries, and exception handling. From `03-files-and-data`, it assumes reading and writing files, JSON, and serialization. From `04-git`, it assumes you can initialize a repository and commit your work as you go.

---

## How to Learn

For each concept, follow the same loop:

1. **Understand** what the database is doing on disk.
2. **Try it** in a real SQLite database, then open the file and inspect it.
3. **Break it on purpose**: insert bad data, omit a primary key, run a query without a WHERE clause.
4. **Fix it**, and notice exactly what changed.

Databases fail in quiet ways. A missing index slows a query without raising an error. A missing constraint lets bad data in. A forgotten transaction leaves data half-saved. Inspecting the real database after every step builds the habit that catches those.

---

## Getting Unstuck

The [SQLite documentation](https://www.sqlite.org/docs.html) is concise and complete. The [Python sqlite3 module reference](https://docs.python.org/3/library/sqlite3.html) covers everything about using SQLite from Python.

The quickest check of all is to open the database file with the `sqlite3` command-line tool or a GUI browser. Whatever your program wrote is sitting there, exactly as it will be read back.

---

## What You Should Be Able to Do

By the end of this section, you should be able to:

- create a SQLite database and define tables with schema
- choose appropriate data types and add primary keys and constraints
- write SQL to insert, read, update, and delete data
- filter and sort results with WHERE and ORDER BY
- model one-to-many and many-to-many relationships
- write joins and aggregation queries
- explain normalization and when to apply it
- wrap multiple statements in a transaction
- create indexes and read query plans
- use SQLite from Python with the sqlite3 module

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | the mental models and the SQL, from why databases exist through Python integration |
| `examples/` | eight complete, working programs built on the shop catalog |
| `exercises/` | nine practice problems with starter databases and a `self_check()` |
| `projects/` | two larger projects: importing JSON into SQLite, and a library management system |
| `debugging/` | broken databases reported as symptoms, to investigate and fix |
| `checkpoint.md` | a self check, with a new task you complete on your own |

---

## The Real Goal

The most important thing you're learning here goes beyond SQL:

> Can you model data so it stays correct, complete, and fast as the application grows?

Every backend system answers that question constantly. Schemas, relationships, constraints, transactions. They are all answers to how you keep data trustworthy. Databases are where you learn to ask that question before you ever touch a production system.

---

## Completion

You're ready to move on once you can design a schema, write SQL, model relationships, handle transactions, and query from Python without looking anything up.

**Next:** the next module in the Foundations path, where everything you build gets a database behind it.
