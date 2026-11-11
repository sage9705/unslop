# Cohesion

*`00-foundations/10-application-architecture/concepts/10-cohesion.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you decide which functions belong together in the same module?

---

## What Cohesion Means

**Cohesion** measures how closely related the responsibilities inside a single module or function are.

- **High cohesion (good):** Everything in `tasks.py` is about managing tasks (`create_task`, `get_task`, `update_task`, `delete_task`). Every function works toward the same purpose.
- **Low cohesion (confusing):** A module called `misc.py` contains `create_task()`, `format_date()`, `send_email()`, and `connect_sqlite()`. Those functions have nothing to do with each other.

---

## Cohesion at the Function Level Too

Cohesion applies to functions as well as modules:
- A 15-line function `validate_task_payload(data)` has **high cohesion**: every line checks task input.
- A 120-line function `process_request()` that parses headers, validates JSON, runs 3 SQL queries, and formats an error has **low cohesion**.

When a module or function has high cohesion, you can describe what it does in one short sentence.

---

## Where This Shows Up

In `exercises/02-split-a-large-module/`, you will take a low-cohesion module mixing users, projects, and date formatting and split it into cohesive modules.

---

## Try It

Look at a module in one of your earlier projects. Can you summarize its purpose in one sentence without using the word "and" three times?

---

## What You Need to Understand

- Cohesion is how strongly the parts inside a module or function belong together.
- High cohesion makes code easier to name, locate, and reason about.
- Avoid low-cohesion "grab-bag" files like `utils.py` or `helpers.py`.

---

## Checkpoint

1. What is the difference between high cohesion and low cohesion?
2. Why is `tasks.py` more cohesive than `utils.py`?
