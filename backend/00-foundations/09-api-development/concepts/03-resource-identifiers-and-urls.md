# Resource Identifiers and URLs

*`00-foundations/09-api-development/concepts/03-resource-identifiers-and-urls.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Once you know what your resources are, how does a client point to a specific one?

---

## Collections vs. Individual Resources

In an HTTP API, URLs represent **where** resources live. There are two basic kinds of URLs:

1. **Collection URL:** points to a group of resources of the same type.
   ```
   /tasks
   /users
   /projects
   ```
2. **Individual Resource URL:** points to one specific item inside a collection using its unique identifier.
   ```
   /tasks/12
   /users/5
   /projects/8
   ```

---

## Unique Identifiers

Every individual resource needs a **unique identifier** (ID) so the server can find it unambiguously.

Common ID formats include:

- **Auto-incrementing integers:** `1`, `12`, `405` (simple, readable, common in SQLite/SQL).
- **UUIDs:** `550e8400-e29b-41d4-a716-446655440000` (harder to guess, useful across distributed systems).
- **Slugs:** `website-redesign` (human-readable, often used for public pages).

Whichever you choose, the identifier in `/tasks/12` uniquely identifies task `12`.

---

## Resource Paths and Naming Conventions

Good resource URLs are predictable:

- **Use plural nouns** for collections: `/tasks`, `/projects`, `/users` (not `/task` for one and `/users` for another).
- **Use lowercase** and hyphens if a resource name has multiple words: `/project-members`, not `/ProjectMembers` or `/project_members`.
- **Keep IDs in the path** for identifying a resource: `/tasks/12` rather than `/getTask?id=12`.

---

## Nested Resource Paths

When one resource belongs to another, URLs can express that hierarchy:

```
/projects/8/tasks
```

This means: "the collection of tasks belonging to project `8`."

And a specific task inside that project could be addressed as:

```
/projects/8/tasks/12
```

Or directly via its own top-level resource path:

```
/tasks/12
```

Keep nesting shallow—one or two levels at most. Deep paths like `/users/5/projects/8/tasks/12/comments/3` are hard to read and maintain.

---

## Where This Shows Up

In `08-http-deep-dive`, you learned the difference between URL paths and query parameters. Resource identifiers belong in the **path** (`/tasks/12`), while options like filtering or sorting belong in **query parameters** (`/tasks?completed=false`).

---

## Try It

Write the URL paths for:

1. All users
2. User with ID `7`
3. All tasks belonging to project `3`
4. Comment with ID `19`

---

## What You Need to Understand

- Collection URLs (`/tasks`) address a group of resources; item URLs (`/tasks/12`) address a single resource.
- Every individual resource needs a unique identifier.
- Use consistent plural lowercase nouns for resource paths.
- Nested paths (`/projects/8/tasks`) express ownership or containment, but should stay shallow.

---

## Checkpoint

1. What is the difference between `/tasks` and `/tasks/12`?
2. Why is `/tasks/12` preferred over `/getTask?id=12`?
3. What does `/projects/8/tasks` represent?
