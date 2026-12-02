# Exercise 01: Handle Invalid Input

*`00-foundations/12-error-handling-reliability/exercises/01-handle-invalid-input/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Distinguish invalid client input from runtime exceptions.

## What You Need to Build

Write a `parse_create_task(raw_body)` function that:
1. Rejects malformed JSON (`json.JSONDecodeError`) with a clear `INVALID_JSON` error.
2. Rejects non-dict JSON bodies (like `[1, 2]`) with `INVALID_JSON`.
3. Validates `title` (non-empty string, <= 200 chars) and `priority` (`low`, `medium`, `high`), returning field-level `details` without raising an unhandled exception.
