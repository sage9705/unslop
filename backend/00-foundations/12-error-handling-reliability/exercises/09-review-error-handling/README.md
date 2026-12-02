# Exercise 09: Review Error Handling

*`00-foundations/12-error-handling-reliability/exercises/09-review-error-handling/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Inspect [`bad_api.py`](./bad_api.py). Every endpoint wraps its entire body in `try...except Exception:` and returns a `200 OK` success-shaped JSON response (`{"ok": True, "data": None}`)!

## What You Need to Do

1. List every dangerous error-handling pattern in `bad_api.py` (swallowed exceptions, misleading `200 OK`, missing rollback, unclosed file, leaked error string).
2. Redesign and rewrite `bad_api.py` so:
   - Validation errors return `400`.
   - Missing tasks return `404`.
   - Multi-step writes roll back on failure.
   - Files use `with`.
   - Unexpected errors log with `logging.exception` and return `500`.
