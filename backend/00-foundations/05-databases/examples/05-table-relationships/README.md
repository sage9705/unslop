# Table Relationships

*`00-foundations/05-databases/examples/05-table-relationships/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates one-to-many (customers to orders) and many-to-many (orders to products through order_items) relationships with foreign keys and a junction table.

## Concepts It Demonstrates

- [`14-table-relationships.md`](../../concepts/14-table-relationships.md), one-to-many, one-to-one, many-to-many, junction tables
- [`09-constraints.md`](../../concepts/09-constraints.md), FOREIGN KEY enforcement

## How to Run

```bash
sqlite3 shop.db < schema.sql
sqlite3 shop.db < seed.sql
sqlite3 shop.db < queries.sql
```

## Sample Output

```
Customer Alice has 2 orders.
Order 1 contains 2 items: Rice bag (2), Sugar (1).
```

## Try Changing

- Add a `loyalty_accounts` table with a one-to-one relationship to `customers`.
- Add a `categories` table and give products a category_id foreign key.
- Insert an order_item with a product_id that does not exist. Confirm the foreign key rejects it.
