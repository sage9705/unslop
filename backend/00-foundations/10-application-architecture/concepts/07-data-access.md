# Data Access

*`00-foundations/10-application-architecture/concepts/07-data-access.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Where should SQL queries and SQLite connection handling live so they don't clutter your route handlers or business rules?

---

## Separating Persistence from Business Rules

In a growing API, you have two very different kinds of logic:
- **Application rules:** "A task must have a valid title and belong to an existing project."
- **Data access:** "Open SQLite, run `INSERT INTO tasks ...`, commit, and map the `sqlite3.Row` into a dictionary."

If SQL queries are scattered across route handlers and business functions:
- Adding a new column to `tasks` forces you to hunt down `SELECT` and `INSERT` statements in ten different files.
- Business functions become tied to SQLite syntax and `sqlite3.Row` objects.

---

## A Data-Access Module

Create a dedicated data-access module (e.g., `db.py` or `data_access.py`) with focused functions:

```python
# db.py
def get_project_by_id(conn, project_id):
    row = conn.execute("SELECT id, name FROM projects WHERE id = ?", (project_id,)).fetchone()
    return dict(row) if row else None

def insert_task(conn, project_id, title, priority, created_at):
    cursor = conn.execute(
        "INSERT INTO tasks (project_id, title, completed, priority, created_at) VALUES (?, ?, 0, ?, ?)",
        (project_id, title, priority, created_at),
    )
    conn.commit()
    return cursor.lastrowid
```

Now your business logic simply calls `get_project_by_id(conn, project_id)` and `insert_task(...)` without writing raw SQL.

---

## Where This Shows Up

In `examples/04-data-access-separation/src/db.py`, all SQL queries and connection setup live in `db.py`, leaving `services.py` clean and SQL-free.

---

## Try It

Look at `debugging/04-database-logic-in-handlers/` to see how moving SQL out of a handler simplifies both the handler and the query code.

---

## What You Need to Understand

- Data access handles database connections, SQL queries, and mapping rows to Python dictionaries.
- Separating data access keeps SQL out of route handlers and business logic.
- You do not need complex ORM frameworks or abstract repository classes to separate data access cleanly.

---

## Checkpoint

1. What is the difference between application logic and data-access logic?
2. Why is scattering SQL queries across route handlers hard to maintain?
