# Exercise 05: Test Database Operations

*`00-foundations/11-testing/exercises/05-test-database-operations/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Verify SQLite queries, row serialization, and foreign-key constraints using an isolated temporary database.

## What You Need to Build

In `test_database.py` with `setUp()` creating a `:memory:` SQLite DB (`PRAGMA foreign_keys = ON`):
1. Test inserting a project and inserting a task under it.
2. Test `fetch_task_by_id` returns `completed` as a Python `bool` (`False`, not `0`).
3. Test inserting a task with a non-existent `project_id` raises `sqlite3.IntegrityError`.
4. Test `delete_task` removes the row and `fetch_task_by_id` returns `None`.
