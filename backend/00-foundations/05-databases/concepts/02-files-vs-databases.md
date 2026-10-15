# Files vs Databases

*`00-foundations/05-databases/concepts/02-files-vs-databases.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

When should you use a file, and when should you use a database?

---

## When Files Are the Right Tool

Files are perfect for:

- A single document: a README, a config file, a log file.
- Data that one program reads and writes alone.
- Data that does not need searching: images, videos, serialized blobs.
- Small, static data that rarely changes.

Files are simple, portable, and need no server. If your data fits in one file and one process touches it, a file is often the best choice.

---

## When Databases Are the Right Tool

Databases are perfect for:

- Data that many programs or users access at once.
- Data that must be searched, filtered, or sorted.
- Data where correctness matters more than convenience.
- Data that grows beyond what fits comfortably in memory.
- Data that must survive crashes without corruption.

---

## A Side-by-Side Comparison

| Concern | File | Database |
|---|---|---|
| Search | read whole file | query with WHERE |
| Update one field | rewrite whole file | update one row |
| Concurrent writes | last write wins | locks and transactions |
| Integrity | none | constraints and types |
| Scale | slows as file grows | indexes and optimization |

---

## Where This Shows Up

The shop's daily sales log can stay a file: one program appends one line per sale, nobody searches it. The product catalog, customer list, and order history must be a database: many programs read them, they must be searched, and correctness matters.

---

## Try It

Take `catalog.txt` from `01-programming`. Write a Python script to find the product with the highest price. Time it. Now imagine doing that for a million products. The file approach reads every line. The database approach uses an index and touches only the rows it needs.

---

## What You Need to Understand

- files are right for single documents, single writers, and no searching
- databases are right for concurrency, searching, integrity, and scale
- choose the simplest tool that meets your requirements, not the most powerful one

---

## Exercise

For each of these, decide file or database and explain why: a shopping list on your phone, a bank's account ledger, a blog's article text, a web server's access log, a multiplayer game's player inventory.

---

## Checkpoint

Explain, in your own words:

1. When is a file the better choice over a database?
2. When is a database the better choice over a file?
3. What single question should you ask to decide?
