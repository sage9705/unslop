# Databases Checkpoint

*`00-foundations/05-databases/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that's useful information. Go back to the relevant file in `concepts/` and spend more time there.

The bar is simple: you should be able to sit down with a SQLite database, design a schema, write SQL to insert read update and delete data, model relationships, run joins and aggregations, handle transactions, and query from Python without reading it off the screen.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first. If you get stuck on one, that tells you exactly where to go back and review.

1. What problem does a database solve that a plain file cannot?
2. What is the difference between a table, a row, and a column?
3. What does a primary key do, and why does every table need one?
4. What is the difference between a constraint and a data type?
5. What does SQL stand for, and what is the difference between a statement and a query?
6. What is the difference between INSERT and UPDATE?
7. What does a JOIN do, and when do you need one?
8. What is aggregation, and what is the difference between COUNT and SUM?
9. What is normalization, and when would you denormalize?
10. What does a transaction guarantee, and what happens if it fails halfway through?
11. What does an index do, and when does it help versus hurt performance?
12. How do you use SQLite from Python?

---

## Part 2: Build Something New

Every exercise so far has described its steps in detail. This one leaves the design to you.

**The problem:** Build a small database for the shop's order system. The real deliverable is a well-designed schema and clean SQL, not a fancy application.

### Setup

1. Make a new empty folder anywhere, for example `shop-orders/`.
2. Create `schema.sql` with your table definitions.
3. Create `seed.sql` with some initial data.
4. Create `queries.sql` with the queries the owner needs.

### What the database must do

Work through it the way the rest of Unslop has taught you:

- **Design tables.** At minimum: `products`, `customers`, and `orders`. Each table needs a primary key and sensible columns with data types.
- **Add constraints.** Use NOT NULL, UNIQUE, CHECK, and FOREIGN KEY where appropriate. The database should reject bad data.
- **Create relationships.** Orders reference customers. Order items reference products and orders.
- **Insert seed data.** Add enough data to make queries meaningful: several products, several customers, several orders with multiple items.
- **Write queries.** The owner needs: total sales per customer, most popular product, all orders in a date range, products running low on stock.
- **Use a transaction.** When placing an order, deduct stock and create the order in one transaction.
- **Add an index.** Index the column you query most often, and explain why.

### Then break it on purpose

Try to insert bad data: a negative price, an order for a customer that does not exist, a duplicate product code. Confirm the database rejects it. Then deliberately break a constraint and see what error you get.

### Verify your work

From inside your folder:

- `sqlite3 shop.db < schema.sql`: should run without errors.
- `sqlite3 shop.db < seed.sql`: should load all seed data.
- `sqlite3 shop.db < queries.sql`: should return the expected results.
- Run each query twice; results should be identical.

---

## Part 3: The Final Question

Close the file. Do not look at your database or your SQL.

Can you explain, from memory, what a primary key is, how a foreign key connects two tables, what a transaction guarantees, and why an index matters?

If yes, you are ready to move on. If not, that's useful information. Go back to the part that felt uncertain:`concepts/08-primary-keys.md`, `concepts/14-table-relationships.md`, `concepts/18-transactions.md`, `concepts/19-indexes.md`, or `concepts/21-using-databases-with-python.md`. Return when it feels solid.

---

## What's Next

Once this genuinely feels solid, move on to the next module in the Foundations path. Databases give your programs a place to keep data that is correct, complete, and fast. Everything you build after this gets that same foundation by default.

Everything you just practiced, designing schemas, writing SQL, modeling relationships, handling transactions, querying from Python, is the same skill you will use on real projects: a solo script or a production system, the scale changes, the way you think about data does not.
