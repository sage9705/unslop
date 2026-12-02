# Exercise 07: Clean Up Resources

*`00-foundations/12-error-handling-reliability/exercises/07-clean-up-resources/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A function exports tasks to a temporary JSON file using `f = open(path, "w")` without `with` or `try/finally`. When serialization fails midway, the file handle leaks.

## What You Need to Build

1. Rewrite the function using `with open(...)` (and `with sqlite3.connect(...)` / `try...finally: conn.close()`).
2. Write a small test that raises an error mid-export and verifies the file handle is closed (`handle.closed is True`).
