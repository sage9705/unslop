# Exercise 06: Protect Database Operations

*`00-foundations/12-error-handling-reliability/exercises/06-protect-database-operations/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Creating a project and its initial default task requires two `INSERT` statements. If the second `INSERT` fails, an empty project is left behind.

## What You Need to Build

1. Write `create_project_with_initial_task(conn, project_name, task_title)` wrapped in `with conn:`.
2. Write a `unittest` test that simulates a failure on the second `INSERT` (e.g., invalid `task_title` constraint) and asserts that **zero** projects were committed to the database.
