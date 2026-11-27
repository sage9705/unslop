# Exercise 04: Test Business Logic

*`00-foundations/11-testing/exercises/04-test-business-logic/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Test application operations (`create_task`, `complete_task`, `delete_task`) without starting an HTTP server.

## What You Need to Build

Using a `TaskService` class or module with `setUp()` creating a fresh store per test:
1. Test creating a task sets `completed=False` and `priority="medium"` by default.
2. Test completing a task sets `completed=True`.
3. Test deleting a task removes it, and deleting it a second time raises `LookupError`.
4. Confirm tests pass in any order.
