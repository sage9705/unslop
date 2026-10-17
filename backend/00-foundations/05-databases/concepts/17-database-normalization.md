# Database Normalization

*`00-foundations/05-databases/concepts/17-database-normalization.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Data is duplicated across tables. When is that okay, and when is it a problem?

---

## What Normalization Is

**Normalization** is the process of organizing data to reduce redundancy and improve integrity. You split data into related tables so each fact is stored in one place. The normal forms (1NF, 2NF, 3NF) are rules of thumb for good design.

---

## First Normal Form (1NF)

Each column holds a single value. No repeating groups. No lists in a cell.

Bad: `products.tags = 'grains, staple, food'`. One column holds multiple values.

Good: a separate `product_tags` table with one tag per row.

---

## Second Normal Form (2NF)

1NF plus: every non-key column depends on the whole primary key, not part of it. This matters for composite keys. If a column depends on only one part of a two-column key, move it to its own table.

---

## Third Normal Form (3NF)

2NF plus: no non-key column depends on another non-key column. No transitive dependencies.

Bad: `orders(customer_id, customer_name, total)`. `customer_name` depends on `customer_id`, not directly on the order id. Move `customer_name` to `customers`.

Good: `orders(customer_id, total)` and `customers(id, name)`.

---

## Where This Shows Up

The shop stores customer info once, in `customers`. Orders reference the customer by id. If the customer's address changes, you update one row, not every order. That is normalization.

---

## Denormalization

**Denormalization** intentionally duplicates data to improve read performance. You store the customer's name on the order so you do not have to join. It is a performance trade-off: reads are faster, writes are more complex, and data can become inconsistent. Denormalize only after you measure a real problem.

---

## Try It

Take an unnormalized table with customer names repeated on every order. Split it into `customers` and `orders`. Update one customer's name and confirm only one row changed.

---

## What You Need to Understand

- normalization reduces redundancy by storing each fact in one place
- 1NF: no repeating groups or multi-value cells
- 2NF: non-key columns depend on the whole key
- 3NF: no transitive dependencies between non-key columns
- denormalization duplicates data for read performance, at a cost

---

## Exercise

Find a denormalized table in your shop schema: data repeated across rows. Split it into two normalized tables. Write the foreign key that connects them.

---

## Checkpoint

Explain, in your own words:

1. What is normalization?
2. What does 3NF require that 2NF does not?
3. When would you denormalize, and what is the cost?
