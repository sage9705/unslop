# Exercise 02: Handle Expected Errors

*`00-foundations/12-error-handling-reliability/exercises/02-handle-expected-errors/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice catching specific, predictable exceptions instead of a blanket `except Exception`.

## What You Need to Build

Write a function `load_tasks_file(path)` that:
1. Catches `FileNotFoundError` and returns `[]` (expected when no file exists yet).
2. Catches `json.JSONDecodeError` and raises a clear `ValueError("Corrupted tasks file")`.
3. Does **not** catch unrelated errors like `PermissionError` or `MemoryError`.
