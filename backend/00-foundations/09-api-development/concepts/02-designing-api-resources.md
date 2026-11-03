# Designing API Resources

*`00-foundations/09-api-development/concepts/02-designing-api-resources.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Before writing a single URL or route handler, how do you decide what "things" your API is actually about?

---

## Entities as Resources

In API design, a **resource** is a core concept or entity that your application manages and exposes to clients.

Instead of thinking in terms of actions or function names (`createTask`, `getUserEmail`, `deleteComment`), start by listing the nouns in your application domain.

For a Task Management Application, the main domain entities are:

```
Task Management Application
│
├── Users
├── Projects
├── Tasks
└── Comments
```

Each of these becomes a resource in your API:

- **Users**: people who own projects and tasks
- **Projects**: containers that group related tasks
- **Tasks**: individual units of work
- **Comments**: notes attached to a task

---

## Domain First, Endpoints Second

A common mistake is jumping straight to writing endpoints as features come to mind:

- `/getUsers`
- `/addTaskToProject`
- `/markTaskComplete`
- `/fetchCommentsForTask`

When you design around actions instead of resources, your endpoint list grows messy and inconsistent. Every new feature invents a new naming pattern.

When you model **resources first**, the structure becomes obvious:

- Each resource has a clear boundary (what belongs to a `Task` vs. what belongs to a `Project`).
- Operations on those resources follow standard patterns (list, create, read, update, delete).

---

## What Makes a Good Resource?

1. **It is a noun, not a verb.** (`tasks`, not `createTask`)
2. **It represents something meaningful to the client.** Clients care about `tasks` and `projects`, not internal database join tables or cache entries.
3. **It has clear attributes.** For example, a `Task` has `id`, `title`, `completed`, `priority`, `project_id`, `created_at`.

---

## Resources vs. Database Tables

Resources often correspond to database tables, but they do not have to match one-to-one.

- A database might have a `task_tags` join table, while the API simply exposes `tags: ["backend", "urgent"]` on a `Task` resource.
- A database table might store `password_hash`, which the `User` resource never exposes.

Think of resources as the **client-facing model** of your domain.

---

## Where This Shows Up

In `05-databases`, you modeled tables and relationships. Here, you use that same domain thinking to decide what your API exposes to the outside world.

---

## Try It

Imagine you are building an API for a small online bookstore. List the 3–5 main resources the API should expose (nouns, not actions) and write 3 attributes for each.

---

## What You Need to Understand

- Resources are the core domain entities your application manages.
- Always identify your resources before designing URLs and endpoints.
- Resources are nouns (`users`, `projects`, `tasks`), not actions.
- API resources represent the client-facing model, not necessarily raw database tables.

---

## Checkpoint

1. Why should you model resources before writing endpoints?
2. What are the four main resources in the Task Management Application?
3. Give an example of a database detail that should not be exposed directly as an API resource or field.
