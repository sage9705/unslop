# Exercise 04: Introduce a Data Access Module

*`00-foundations/10-application-architecture/exercises/04-introduce-a-data-access-module/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Your `services.py` module currently contains raw `conn.execute("SELECT ...")` and `INSERT` SQL statements alongside business rules.

## What You Need to Build

1. Create `data_access.py` containing `fetch_all_tasks(conn)`, `fetch_task_by_id(conn, task_id)`, and `insert_task(conn, title, priority)`.
2. Return plain Python dictionaries (with `completed` converted to `bool`) from `data_access.py`.
3. Update `services.py` to call `data_access` instead of running SQL directly.
4. Verify with `curl` that `GET /tasks` and `POST /tasks` behave identically before and after.

## Concepts You'll Need

- [`07-data-access.md`](../../concepts/07-data-access.md)
- [`11-coupling.md`](../../concepts/11-coupling.md)
