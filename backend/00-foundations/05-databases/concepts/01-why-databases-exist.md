# Why Databases Exist

*`00-foundations/05-databases/concepts/01-why-databases-exist.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You already know how to save data to a file. So why do we need databases at all?

---

## Where Files Break Down

In `03-files-and-data`, you saved the shop catalog to `catalog.txt`. That works for one file, one program, one computer. It breaks down fast when:

- The file grows to hundreds of thousands of lines. Finding one product means reading the whole file.
- Two programs write to the file at the same time. One overwrite destroys the other's changes.
- You want to answer questions like "which customers spent more than $100 last month?" That requires scanning every line and parsing every record.
- You need to update one field in one record without rewriting the whole file.

Files are good for storing a single document. Databases are good for storing data that must be searched, updated, and shared.

---

## What a Database Does

A database is a program whose only job is to store and manage data reliably. It handles:

- **Persistence.** Data survives restarts and crashes.
- **Concurrency.** Many readers and writers can work at once without corrupting each other.
- **Integrity.** Rules prevent bad data from entering.
- **Querying.** You can ask for exactly the data you need, not the whole file.
- **Performance.** Indexes make finding data fast even at scale.

---

## Where This Shows Up

A web application does not save user accounts to a text file. It saves them to a database. An e-commerce site does not scan a file to find today's orders. It queries a database. Every system that matters stores its data in a database because files cannot guarantee correctness under real-world load.

---

## Try It

Open `shop-inventory-tracker/catalog.txt` from `01-programming`. Time how long it takes to count products. Now imagine that file with a million lines. That is the moment a file stops being enough and a database begins.

---

## What You Need to Understand

- files store data but cannot search, update, or share it reliably
- a database is a program that manages data: persistence, concurrency, integrity, querying, performance
- databases exist because files break down at scale and under concurrency

---

## Exercise

List five pieces of information the shop tracks that would be painful to manage in a text file: product prices, customer addresses, order history, delivery dates, and stock levels. For each, write down what could go wrong if two people edited the file at the same time.

---

## Checkpoint

Explain, in your own words:

1. What three problems does a database solve that a plain file cannot?
2. Why is concurrency hard with files but easy with databases?
3. What five things does a database handle for you?
