# Business Logic

*`00-foundations/10-application-architecture/concepts/06-business-logic.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What is "business logic," and why shouldn't it live inside your HTTP handlers?

---

## Rules That Define What Your Application Does

**Business logic** (or **application logic**) is the set of rules and workflows that describe how your application behaves—independent of HTTP or SQLite.

For a Task Management application, business rules include:
- A task must have a non-empty `title`.
- A task must belong to an existing project (`project_id`).
- New tasks start with `completed = False` and default `priority = "medium"`.
- A completed task cannot be marked pending without explicitly updating `completed` to `False`.
- A user email must be unique when registering.

Notice that none of these rules mention HTTP status codes, JSON headers, or `SELECT` statements.

---

## Why Business Logic Should Be Independent of HTTP

Imagine tomorrow you also want to:
- import tasks from a CSV file using a CLI script, or
- run a nightly script that creates recurring tasks.

If your task-creation rules live inside `do_POST(self)` in an HTTP handler, your CLI script cannot reuse them!

When business logic lives in plain Python functions (for example, in `services.py`), **any** caller—an HTTP route, a CLI tool, or a unit test—can call `create_task(title, project_id)` and get the exact same rules enforced.

---

## Where This Shows Up

In `examples/03-route-and-business-logic/src/services.py`, task validation and creation rules live in plain Python functions with no `http.server` imports.

---

## Try It

List 3 business rules for a Library app (books, borrowers, loans) that have nothing to do with HTTP or SQL.

---

## What You Need to Understand

- Business logic defines what the application does and enforces domain rules.
- Business logic should not depend on HTTP (`http.server`, headers, status lines).
- Keeping business logic in plain Python functions lets HTTP handlers, CLI scripts, and tests share the same rules.

---

## Checkpoint

1. Give two examples of business rules in the Task Management API.
2. Why is it a problem if business logic is trapped inside `do_POST`?
