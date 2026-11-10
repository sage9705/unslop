# Responsibilities and Boundaries

*`00-foundations/10-application-architecture/concepts/02-responsibilities-and-boundaries.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

When an API handles a request, what are the distinct jobs it actually performs?

---

## Five Jobs in One Request

Consider what happens when a client sends `POST /projects/1/tasks` with `{"title": "Write tests"}`:

1. **Receiving an HTTP request:** Reading `self.path`, `self.headers`, `Content-Length`, and parsing the JSON body.
2. **Validating incoming information:** Checking that `title` is a non-empty string under 200 characters.
3. **Applying business rules:** Verifying project `1` exists, setting default `priority = "medium"` and `completed = false`.
4. **Retrieving and storing database records:** Running `SELECT` and `INSERT` queries against SQLite.
5. **Formatting the response:** Serializing the created task to JSON and sending `201 Created` with `Content-Type` and `Content-Length`.

---

## Why Boundaries Matter

Each of those five jobs changes for different reasons:

- Changing an HTTP status code or header is an **HTTP** change.
- Changing the max length of a task title is a **validation** change.
- Changing how SQLite stores booleans (`0`/`1`) is a **database** change.

When all five live in one function, a database change risks breaking HTTP formatting, and an HTTP change gets tangled up with SQL. Drawing a **boundary** around each responsibility keeps each job focused.

---

## Where This Shows Up

In `design/01-identifying-responsibilities.md`, you will inspect a single-file handler and label which lines belong to each responsibility.

---

## Try It

Trace `DELETE /tasks/12` and list the distinct responsibilities involved from receiving the request to returning `204 No Content`.

---

## What You Need to Understand

- A single API request involves distinct responsibilities: HTTP handling, validation, business rules, data access, and response formatting.
- Different responsibilities change for different reasons.
- Clear boundaries prevent one kind of change from breaking unrelated code.

---

## Checkpoint

1. List five distinct responsibilities inside a typical `POST /tasks` request.
2. Why shouldn't database formatting and HTTP header handling live inside the same function?
