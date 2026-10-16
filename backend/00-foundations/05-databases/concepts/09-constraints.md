# Constraints

*`00-foundations/05-databases/concepts/09-constraints.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Constraints are rules the database enforces. What are they, and what happens when you break one?

---

## What a Constraint Is

A **constraint** is a rule on a column or table that the database checks on every insert and update. If the rule is violated, the database rejects the change and raises an error. Constraints keep bad data out.

---

## Common Constraints

| Constraint | What It Enforces |
|---|---|
| NOT NULL | the column must have a value |
| UNIQUE | no two rows share the same value |
| CHECK | the value meets a condition |
| FOREIGN KEY | the value exists in another table |
| PRIMARY KEY | combines NOT NULL and UNIQUE for identity |

---

## Examples

```sql
name TEXT NOT NULL,
email TEXT UNIQUE,
price REAL CHECK (price > 0),
customer_id INTEGER REFERENCES customers(id)
```

- `NOT NULL` on `name` means every product must have a name.
- `UNIQUE` on `email` means no two customers share an email.
- `CHECK (price > 0)` means prices cannot be negative or zero.
- `FOREIGN KEY` on `customer_id` means every order must reference a real customer.

---

## What Happens When You Violate a Constraint

The database raises an error and the statement does nothing. No data is changed. This is by design: the database would rather refuse than store bad data.

---

## Where This Shows Up

Constraints are your first line of defense. They catch bugs at the database level before bad data corrupts your application. A negative price in `products` would break checkout. A foreign key violation means an order refers to no customer. Constraints prevent both.

---

## Try It

Create a table with `price REAL CHECK (price > 0)`. Try inserting a negative price. Notice the error. Try inserting zero. Notice the error. Try inserting a positive price. Notice it succeeds.

---

## What You Need to Understand

- a constraint is a rule the database enforces on every insert and update
- violating a constraint raises an error and changes nothing
- NOT NULL, UNIQUE, CHECK, FOREIGN KEY, and PRIMARY KEY are the common constraints
- constraints keep bad data out of the database

---

## Exercise

Add constraints to every column in your shop schema. Which columns need NOT NULL? Which need UNIQUE? Which need CHECK? Which need FOREIGN KEY? Explain each choice.

---

## Checkpoint

Explain, in your own words:

1. What is a constraint, and what happens when you violate one?
2. What does NOT NULL do? What does UNIQUE do?
3. What does CHECK do, and what does FOREIGN KEY do?
