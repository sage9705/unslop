# Exercise 03: Investigate Unexpected Errors

*`00-foundations/12-error-handling-reliability/exercises/03-investigate-unexpected-errors/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

An endpoint catches `Exception` and returns `400 Bad Request: "Invalid input"` even when the real bug is a `KeyError` or `sqlite3.OperationalError`.

## What You Need to Do

1. Explain why turning unexpected bugs into `400` hides real server defects.
2. Separate the handler into:
   - Specific `except ValidationError:` → `400`
   - Specific `except NotFoundError:` → `404`
   - Top-level `except Exception:` → `logger.exception(...)` + `500 INTERNAL_ERROR`.
