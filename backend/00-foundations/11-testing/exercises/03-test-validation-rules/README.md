# Exercise 03: Test Validation Rules

*`00-foundations/11-testing/exercises/03-test-validation-rules/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Verify all input validation rules for creating and updating tasks.

## What You Need to Build

Write unit tests for a `validate_task(data)` function covering:
1. Valid `title`, `priority`, and `completed` returns `{}`.
2. Missing `title`, empty `""`, and whitespace `"   "` all produce a `"title"` error.
3. Boundary lengths: `200` chars passes, `201` chars fails.
4. `completed="true"` (string) fails while `completed=True` (bool) passes.
5. Non-dict input (e.g., `None` or `[]`) fails cleanly.
