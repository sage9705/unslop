# REST and Resource-Oriented Design

*`00-foundations/09-api-development/concepts/04-rest-and-resource-oriented-design.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What does "REST API" actually mean in practice, and how does it guide API design?

---

## What REST Is

**REST** (Representational State Transfer) is an architectural style for networked applications. In practical backend development, "RESTful" or **resource-oriented** design means organizing your API around resources and standard HTTP conventions rather than arbitrary function names.

You do not need to memorize academic terminology to use REST well. Focus on five practical ideas:

---

## 1. Resources

Everything your API exposes is modeled as a resource with a URL:

- `/tasks`
- `/tasks/12`
- `/projects/8`

The URL names **what** you are working with, not **what function** the server runs.

---

## 2. Representations

When a client requests `/tasks/12`, the server does not send a Python object or a SQLite row. It sends a **representation** of that resource—most commonly JSON:

```json
{
  "id": 12,
  "title": "Learn SQL",
  "completed": false
}
```

The same resource could even be represented in different formats (like JSON or CSV) if needed.

---

## 3. HTTP Methods

Instead of inventing verbs in the URL (`/createTask`, `/deleteTask`), REST uses standard HTTP methods to express the action:

- `GET` to read
- `POST` to create
- `PATCH` or `PUT` to update
- `DELETE` to remove

---

## 4. Stateless Communication

Each request must contain all the information the server needs to understand and process it. The server does not rely on hidden in-memory state from an earlier request to interpret `/tasks/12`.

---

## 5. Uniform Interface

Every resource in your API follows the same predictable rules:

- Consistent URL patterns (`/tasks`, `/tasks/12`, `/projects`, `/projects/8`)
- Consistent HTTP methods (`GET`, `POST`, `PATCH`, `DELETE`)
- Consistent status codes (`200`, `201`, `400`, `404`)
- Consistent JSON error and data formats

When a developer learns how `/projects` works in your API, they already know how `/tasks` works.

---

## RPC-Style vs. Resource-Oriented

Compare:

```
# Action-based (RPC-style)
POST /createNewTask
GET  /fetchTaskById?taskId=12
POST /completeTask?id=12

# Resource-oriented (REST-style)
POST  /tasks
GET   /tasks/12
PATCH /tasks/12
```

The resource-oriented version exposes **what** the system manages without leaking internal function names.

---

## Where This Shows Up

Nearly every public HTTP API you interact with—GitHub, Stripe, Twilio—uses resource-oriented design at its core.

---

## Try It

Look at these action-style endpoints and rewrite them as resource-oriented endpoints:

1. `GET /listAllProjects`
2. `POST /createProject`
3. `POST /removeProject?id=4`

---

## What You Need to Understand

- REST is a resource-oriented style built on standard HTTP conventions.
- URLs identify resources (nouns); HTTP methods specify actions (verbs).
- Servers exchange representations (like JSON) of resources.
- Requests are stateless, and the interface is uniform across resources.

---

## Checkpoint

1. In resource-oriented design, what goes in the URL and what goes in the HTTP method?
2. What is a "representation" of a resource?
3. Why does a uniform interface make an API easier to use?
