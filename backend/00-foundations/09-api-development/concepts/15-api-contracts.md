# API Contracts

*`00-foundations/09-api-development/concepts/15-api-contracts.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do the developer building an API and the developer calling it agree on how an endpoint behaves?

---

## The Agreement Between Provider and Consumer

An **API contract** is the explicit agreement about what a client must send and what the server guarantees to return.

For example, the contract for `POST /tasks` specifies:

- **Method & Path:** `POST /tasks`
- **Request Headers:** `Content-Type: application/json`
- **Expected Input:**
  ```json
  {
    "title": "Learn Python"
  }
  ```
  (`title` is a required non-empty string, 1–200 chars; `priority` is optional, defaults to `"medium"`.)
- **Success Response:** `201 Created`
  ```json
  {
    "id": 12,
    "title": "Learn Python",
    "completed": false,
    "priority": "medium",
    "created_at": "2026-12-01T10:30:00Z"
  }
  ```
- **Error Responses:** `400 Bad Request` with standard error object if validation fails.

---

## Why Contracts Matter

Suppose a frontend developer writes code expecting `task.completed` to be a boolean (`true`/`false`), and `POST /tasks` to return `201`.

If the backend developer silently renames `completed` to `is_done` or changes it to `"yes"`/`"no"`, the frontend breaks—even though the backend still returns `200`/`201` and valid JSON.

The server broke the **contract**.

---

## What Belongs in a Contract

Every endpoint's contract defines:

1. **Endpoint & HTTP Method** (`PATCH /tasks/{id}`)
2. **Path & Query Parameters** (names, types, defaults)
3. **Request Body Schema** (required vs. optional fields, types, constraints)
4. **Status Codes** (for success and each error case)
5. **Response Body Schema** (exact field names and types)

---

## Contracts Enable Parallel Work and Testing

When a team agrees on the API contract upfront:
- Frontend and mobile developers can build against the expected JSON shape immediately.
- Backend developers know the exact validation rules and response shapes to implement.
- Automated tests can verify that every endpoint still honors its contract.

---

## Where This Shows Up

In `projects/01-task-management-api/api-design/`, you will define the contract for every endpoint before implementing the full server.

---

## Try It

Write a short API contract (Method/Path, Request Body, Success Status & Body, Error Status) for `PATCH /tasks/{id}`.

---

## What You Need to Understand

- An API contract is the agreement between API provider and consumer.
- It defines exact request formats, validation rules, status codes, and response shapes.
- Changing field names, types, or status codes unexpectedly breaks consumers.

---

## Checkpoint

1. What are the five parts of an endpoint's API contract?
2. How can an API break its consumers without crashing or returning a `500` error?
3. Why is it useful to write down an API contract before coding?
