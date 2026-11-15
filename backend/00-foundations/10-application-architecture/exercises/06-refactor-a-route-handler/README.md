# Exercise 06: Refactor a Route Handler

*`00-foundations/10-application-architecture/exercises/06-refactor-a-route-handler/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A `do_PATCH` handler for `/tasks/<id>` is 60 lines long: it parses the URL ID, reads JSON, checks if the task exists in SQLite, validates `title`/`completed`/`priority`, runs `UPDATE`, and formats responses.

## What You Need to Build

1. Make a small refactoring plan:
   - Step 1: Extract `_read_json()` and `_send_error()` helpers on the handler.
   - Step 2: Move field validation into `validation.py`.
   - Step 3: Move `SELECT` and `UPDATE` queries into `data_access.py`.
   - Step 4: Coordinate the update in `services.update_task(conn, task_id, data)`.
2. Keep the handler under ~15 lines, focused only on HTTP parsing and response writing.
3. Verify with `curl` after **each** step that `200`, `400`, and `404` responses stay unchanged.

## Concepts You'll Need

- [`05-route-handlers-and-controllers.md`](../../concepts/05-route-handlers-and-controllers.md)
- [`13-refactoring-existing-code.md`](../../concepts/13-refactoring-existing-code.md)
