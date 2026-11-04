# Working with Related Resources

*`00-foundations/09-api-development/concepts/13-working-with-related-resources.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

In `05-databases`, you connected tables with foreign keys. How do those relationships show up in an API?

---

## Representing Relationships in URLs

Suppose a `Project` contains multiple `Tasks`:

```
PROJECT
  id: 8
  name: Website Redesign

       TASKS
       ├── Design homepage
       ├── Build API
       └── Write tests
```

You can expose this relationship in two main ways:

### 1. Nested Endpoints
```
GET  /projects/8/tasks    # List tasks in project 8
POST /projects/8/tasks    # Create a task inside project 8
```

This reads clearly: "the tasks belonging to project 8." When creating via `POST /projects/8/tasks`, the client does not even need to repeat `project_id: 8` in the body—it is already in the URL.

### 2. Top-Level Endpoints with Foreign Key or Filter
```
GET /tasks/12
GET /tasks?project_id=8
```

Here, a task is still directly addressable at `/tasks/12` once you know its ID, and `/tasks?project_id=8` filters the global task list by project.

---

## When to Nest vs. Keep Flat

**Nested endpoints work well when:**
- A child resource only makes sense in the context of a parent (e.g., `POST /projects/8/tasks` or `GET /tasks/12/comments`).
- You want to scope creation or listing clearly to a parent resource.

**Flat (top-level) endpoints work better when:**
- You already have the child's unique ID (`GET /tasks/12`, `PATCH /tasks/12`, `DELETE /tasks/12`).
- Nesting would go deeper than two levels (`/users/5/projects/8/tasks/12/comments/3` is unnecessarily complex).

A very common, clean pattern combines both:
- `GET /projects/8/tasks` and `POST /projects/8/tasks` for project-scoped operations
- `GET /tasks/12`, `PATCH /tasks/12`, `DELETE /tasks/12` for individual task operations

---

## Validating Relationships

When a client requests `GET /projects/999/tasks` or `POST /projects/999/tasks`, what should happen if project `999` does not exist?

Check whether the parent exists first:
- If project `999` does not exist, return `404 Not Found` (not an empty list `[]` on `GET`, and not a `500` foreign-key crash on `POST`).
- Never allow an orphan task pointing to a non-existent `project_id`. Enforce this both in application validation and with a SQLite `FOREIGN KEY` constraint (`PRAGMA foreign_keys = ON`).

---

## Where This Shows Up

In `examples/07-related-resources/server.py`, you will see projects and tasks connected with SQLite foreign keys and both nested and top-level endpoints.

---

## Try It

Suppose a `Task` can have many `Comments`. Design the endpoints for:
1. Listing all comments on task `12`
2. Adding a comment to task `12`
3. Deleting comment `44`

---

## What You Need to Understand

- Related resources can be exposed through nested endpoints (`/projects/8/tasks`) or top-level endpoints (`/tasks/12`, `/tasks?project_id=8`).
- Keep URL nesting shallow (at most one parent level).
- Always verify the parent resource exists before listing or creating child resources, and enforce foreign keys in the database.

---

## Checkpoint

1. Why is `GET /tasks/12` often preferred over `GET /projects/8/tasks/12`?
2. What should `GET /projects/999/tasks` return if project `999` does not exist?
3. Why should both application code and SQLite `FOREIGN KEY` constraints protect resource relationships?
