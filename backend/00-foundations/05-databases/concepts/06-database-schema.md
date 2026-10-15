# Database Schema

*`00-foundations/05-databases/concepts/06-database-schema.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A database is more than tables. What is its schema, and why does it matter?

---

## What a Schema Is

The **schema** is the structure of the database: every table, every column, every type, every constraint, and every relationship. It is the blueprint. Data is the furniture inside.

You can view the schema with:

```sql
.schema
```

in the sqlite3 command-line tool, or by querying `sqlite_master`.

---

## Schema Is Code

Treat your schema as code. It belongs in version control. When you change the schema, you write a migration, not an edit to a live database. The schema documents what the data means, so anyone reading it understands the system.

---

## Schema vs Data

The schema never changes unless you change it. The data changes constantly. Adding a row does not change the schema. Adding a column does.

---

## Where This Shows Up

The shop's schema includes `products`, `customers`, `orders`, and `order_items`. A new developer reads the schema to understand the system before writing a single line of application code. The schema is the source of truth for what data exists and how it connects.

---

## Try It

Create a database with two tables. Run `.schema` to see the full schema. Add a column to one table with `ALTER TABLE`. Run `.schema` again to see the change.

---

## What You Need to Understand

- the schema is the structure: tables, columns, types, constraints, relationships
- the schema is the blueprint; data is the content
- treat the schema as code and keep it in version control
- the schema changes only when you intentionally change it

---

## Exercise

Draw the schema for the shop's order system: tables, columns, types, and relationships. Write the CREATE TABLE statements for each. Add comments to each statement explaining what the table represents.

---

## Checkpoint

Explain, in your own words:

1. What is a database schema?
2. How is the schema different from the data?
3. Why should the schema live in version control?
