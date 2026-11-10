# Why Application Structure Matters

*`00-foundations/10-application-architecture/concepts/01-why-application-structure-matters.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

If putting all your code in one `app.py` file works today, why bother organizing it into separate modules and layers?

---

## Architecture Is a Response to Complexity

When an API has two endpoints and 80 lines of code, a single file is fine. You can read the whole file in two minutes.

Problems appear as the application grows to 15 endpoints, 4 database tables, validation rules, and error formatting:

1. **Growing complexity:** One 800-line `do_POST` method forces you to keep the entire system in your head at once.
2. **Duplicated logic:** Two routes both check whether a project exists or validate a task title, and over time their checks drift out of sync.
3. **Difficulty locating behavior:** "Where do we set a task's default priority?" requires searching through HTTP parsing and SQL strings.
4. **Unintended side effects:** Changing how a SQL query returns rows accidentally breaks three unrelated endpoints.
5. **Difficulty testing individual parts:** You cannot test a simple business rule without starting an HTTP server and sending `curl` requests.

Architecture is not something you add to make a small project look "enterprise." It is how you keep a growing codebase understandable.

---

## Where This Shows Up

In `examples/01-single-file-application/app.py`, you can see a working single-file server where HTTP routing, validation, business rules, and SQLite queries all live in one class.

---

## Try It

Open `examples/01-single-file-application/app.py` and count how many distinct jobs `do_POST` performs in a single method.

---

## What You Need to Understand

- Small single-file apps are fine at first, but become hard to change as features grow.
- Mixing unrelated concerns causes duplication, fragile edits, and hard-to-find behavior.
- Good structure manages complexity—it is not added for show.

---

## Checkpoint

1. Name three concrete problems that appear when a growing API stays in one large file.
2. Why is architecture a response to complexity rather than a starting template?
