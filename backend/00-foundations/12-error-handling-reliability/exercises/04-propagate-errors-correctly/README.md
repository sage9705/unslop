# Exercise 04: Propagate Errors Correctly

*`00-foundations/12-error-handling-reliability/exercises/04-propagate-errors-correctly/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A `data_access.py` function currently catches `sqlite3.Error` and returns `None`, making the service layer think a database crash is simply "record not found."

## What You Need to Build

1. Update `data_access.get_task(conn, task_id)` to return `None` **only** when the `SELECT` returns no row, and let `sqlite3.Error` propagate upward.
2. Update `services.get_task(conn, task_id)` to raise `NotFoundError` when `None` is returned.
3. Catch `NotFoundError` at the route boundary (`404`) and let unexpected `sqlite3.Error` reach the `500` handler + logger.
