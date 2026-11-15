# Exercise 03: Separate Business Logic

*`00-foundations/10-application-architecture/exercises/03-separate-business-logic/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Your `do_POST` handler currently validates task titles, checks `priority` values, sets default `completed = False`, and creates the task directly inside the HTTP handler.

## What You Need to Build

1. Record baseline `curl` responses for `POST /tasks` (valid, empty title, invalid priority).
2. Extract task validation and creation rules into a plain Python function `create_task(data)` in `services.py` with **no** `http.server` imports.
3. Call `services.create_task(data)` from your route handler and map its result/error to HTTP `201` or `400`.
4. Re-run your `curl` checks and confirm identical responses.

## Concepts You'll Need

- [`03-separation-of-concerns.md`](../../concepts/03-separation-of-concerns.md)
- [`06-business-logic.md`](../../concepts/06-business-logic.md)
