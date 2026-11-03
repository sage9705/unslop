# Designing API Endpoints

*`00-foundations/09-api-development/concepts/06-designing-api-endpoints.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How do you bring resource design and HTTP methods together into a clean, consistent set of endpoints?

---

## Putting Resources and Methods Together

For the `tasks` resource, combining resource paths with HTTP methods gives a complete CRUD interface:

| Method | Endpoint | Responsibility |
|---|---|---|
| `GET` | `/tasks` | List tasks |
| `GET` | `/tasks/12` | Retrieve a task |
| `POST` | `/tasks` | Create a task |
| `PATCH` | `/tasks/12` | Update a task |
| `DELETE` | `/tasks/12` | Delete a task |

Notice how only two URL patterns are needed (`/tasks` and `/tasks/<id>`) to support five distinct operations.

---

## Endpoint Naming and Consistency

Consistency is more important than cleverness. Follow a clear set of rules across every resource:

1. **Plural nouns everywhere:** If you use `/tasks`, also use `/projects` and `/users` (never `/task` alongside `/projects`).
2. **Same pattern for every resource:**
   - `GET /projects` and `GET /projects/<id>`
   - `GET /users` and `GET /users/<id>`
3. **No verbs in paths:** Avoid `/tasks/create`, `/tasks/12/delete`, or `/getTasks`.
4. **No trailing slashes inconsistency:** Pick `/tasks` (without trailing slash) and stick to it.

---

## Resource Boundaries

Keep each endpoint focused on one resource's responsibility:

- `POST /tasks` creates a task; it should not also create a new user and a new project as hidden side effects.
- `PATCH /tasks/12` updates task `12`; it should not mutate unrelated projects.

Clear boundaries make endpoints easier to test, document, and reason about.

---

## Avoiding Overly Complicated URLs

You do not need a separate endpoint for every minor variation:

- Instead of `/tasks/completed` and `/tasks/incomplete`, use a query parameter: `GET /tasks?completed=true`.
- Instead of `/users/5/projects/8/tasks/12/comments`, keep paths shallow: `/tasks/12/comments`.

---

## Where This Shows Up

In `design/02-designing-endpoints.md`, you will translate a set of domain resources into a full endpoint table before writing any code.

---

## Try It

Write a complete endpoint table (Method, Endpoint, Responsibility) for a `projects` resource supporting list, retrieve, create, update, and delete.

---

## What You Need to Understand

- A collection URL and an item URL, combined with HTTP methods, cover standard CRUD operations.
- Consistent naming across all resources reduces confusion for API consumers.
- Keep resource boundaries clear and URL structures shallow.

---

## Checkpoint

1. Why do `POST /tasks` and `GET /tasks` share the same URL?
2. Why is `GET /tasks?completed=true` usually better than `GET /tasks/completed`?
3. What happens to an API when one resource uses `/getProjects` and another uses `/tasks`?
