# What Is a Database

*`00-foundations/05-databases/concepts/03-what-is-a-database.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

We say "database" constantly. What is it, exactly?

---

## A Database Is a Program

A database is not a file. It is a program that runs on your computer (or a server) and manages data for other programs. You send it requests to insert this row, find that row, update this value, and it carries them out, guaranteeing that the data stays correct.

Your program talks to the database. The database talks to the disk. Your program never touches the data files directly.

---

## The Database Engine

The **database engine** is the core program that stores data, enforces rules, handles concurrency, and answers queries. SQLite, PostgreSQL, MySQL, and SQL Server are all database engines. They differ in features and scale, but they all do the same core job.

---

## The Database File

With SQLite, the entire database is a single ordinary file on disk, such as `shop.db`. That file is not meant to be opened in a text editor. Only the database engine reads and writes it. Your program asks the engine for data, and the engine reads the file.

---

## Relational vs Non-Relational

This section covers **relational databases**, where data is organized into tables with rows and columns, and tables relate to each other through keys. Non-relational (NoSQL) databases store data as documents, key-value pairs, or graphs. They are useful, but relational databases are the foundation most backend systems are built on.

---

## Where This Shows Up

Every time you log into a website, the website asks its database "does this user exist, and is this password correct?" Every time you load a product page, the database returns the product's price, stock, and description. Your code never touches the data files; the database engine does.

---

## Try It

Create a file `shop.db` using the `sqlite3` command-line tool or Python's sqlite3 module. List the file with `ls`. It is just a file, but you cannot read it with `cat`. It is a database file, meant only for the engine.

---

## What You Need to Understand

- a database is a program that manages data for other programs
- the database engine stores, enforces, and serves data; your program never touches the data files directly
- SQLite stores the entire database in one file
- relational databases organize data into tables related by keys

---

## Exercise

Open a Python shell and use the sqlite3 module to create a database file. List the file with your terminal. Try to read it with `cat` or a text editor. Confirm it is binary, not plain text.

---

## Checkpoint

Explain, in your own words:

1. What is a database, and how is it different from a file?
2. What does the database engine do?
3. Why can't you read a SQLite database file with a text editor?
