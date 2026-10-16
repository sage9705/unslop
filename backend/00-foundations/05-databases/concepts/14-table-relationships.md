# Table Relationships

*`00-foundations/05-databases/concepts/14-table-relationships.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Tables relate to each other. What are the relationship types, and how do you model them?

---

## Three Relationship Types

| Type | Meaning | Example |
|---|---|---|
| One to one | One row matches one row | A customer has one loyalty account |
| One to many | One row matches many rows | A customer has many orders |
| Many to many | Many rows match many rows | An order has many products; a product appears in many orders |

---

## One to Many: Foreign Keys

The most common relationship. The "many" table holds a foreign key pointing to the "one" table's primary key:

```sql
CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    total REAL NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);
```

`customer_id` is a foreign key. Every order references exactly one customer. One customer can have many orders.

---

## One to One

Model one-to-one by putting a UNIQUE foreign key on one side, or by putting both in the same table. Example: `customers` and `loyalty_accounts`, where each customer has at most one account.

```sql
CREATE TABLE loyalty_accounts (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER UNIQUE NOT NULL,
    points INTEGER NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);
```

`UNIQUE` on `customer_id` ensures one account per customer.

---

## Many to Many: Junction Tables

A many-to-many relationship cannot go directly in either table. You need a **junction table** (also called a join table) that holds pairs of foreign keys:

```sql
CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);
```

An order has many items. A product appears in many orders. The `order_items` table connects them.

---

## Where This Shows Up

The shop: customers one-to-many orders. Orders one-to-many order_items. Products many-to-many orders through order_items. Every real schema is a web of these relationships.

---

## Try It

Create `customers`, `orders`, and `order_items`. Insert one customer, two orders for that customer, and three items across both orders. Query the customer's orders. Query one order's items.

---

## What You Need to Understand

- one to many: the many table holds a foreign key to the one table
- one to one: a unique foreign key or a shared table
- many to many: a junction table with two foreign keys
- FOREIGN KEY enforces that the referenced row exists

---

## Exercise

For the shop, list every relationship: customer to order, order to order item, product to order item. For each, name the type and the column or table that models it.

---

## Checkpoint

Explain, in your own words:

1. What are the three relationship types?
2. How do you model one to many?
3. Why does many to many need a junction table?
