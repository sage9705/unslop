# Exercise 03: Fix Unsafe SQL Queries

*`00-foundations/13-application-security/exercises/03-fix-unsafe-sql-queries/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Replace unsafe SQL string interpolation with parameterized queries and allowlisted sorting.

## What You Need to Build

Fix these three unsafe query patterns in a local SQLite script:
1. `f"SELECT id, title FROM tasks WHERE title LIKE '%{search}%'"` → parameterized `LIKE` with `?`.
2. `f"DELETE FROM tasks WHERE id = {task_id}"` → parameterized `?` after integer validation.
3. `f"SELECT id, title FROM tasks ORDER BY {sort_col}"` → strict allowlist mapping (`{"created_at": "created_at ASC", "-created_at": "created_at DESC"}`), raising `ValueError` on unknown values.
4. Write a `unittest` test verifying `"' OR '1'='1"` cannot return extra rows.
