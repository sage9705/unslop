# Project: Library Management System

*`00-foundations/05-databases/projects/02-library-management-system/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a small library management system database: books, members, and loans. A book can be loaned many times over its life, but only to one member at a time. A member can have many loans.

## What You Need to Build

1. Design the schema: `books`, `members`, `loans`.
2. `books(id, title, author, isbn UNIQUE, available)`.
3. `members(id, name, email UNIQUE, joined_date)`.
4. `loans(id, book_id, member_id, loan_date, due_date, returned_date)` with foreign keys.
5. Insert seed data: several books, several members, several loans (some returned, some active).
6. Write queries: which books are currently available, which member has a specific book, overdue loans (due_date passed and returned_date is NULL).
7. Write a transaction to check out a book: mark unavailable, insert loan. Roll back if the book is already unavailable.
8. Add indexes on `loans(book_id)` and `loans(member_id)`.

## Concepts You'll Need

- [`14-table-relationships.md`](../../concepts/14-table-relationships.md), one to many
- [`09-constraints.md`](../../concepts/09-constraints.md), UNIQUE and FOREIGN KEY
- [`18-transactions.md`](../../concepts/18-transactions.md), check out atomically
- [`19-indexes.md`](../../concepts/19-indexes.md), indexes on foreign keys
- [`16-aggregation-and-grouping.md`](../../concepts/16-aggregation-and-grouping.md), count loans per member

## How to Run

```bash
sqlite3 library.db < schema.sql
sqlite3 library.db < seed.sql
sqlite3 library.db < queries.sql
```

## Verify

- Run `sqlite3 library.db ".schema"`. All four tables with constraints should appear.
- Run `sqlite3 library.db ".indices library"`. Indexes should be listed.
- Run the overdue loans query. It should return only loans past due that are not returned.
