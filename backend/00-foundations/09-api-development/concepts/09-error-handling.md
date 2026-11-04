# Error Handling

*`00-foundations/09-api-development/concepts/09-error-handling.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Things go wrong in every API. What kinds of failures can happen, and how should the server classify them?

---

## Common Categories of API Failures

Not every failure is the same. A client sending bad data is very different from the server crashing.

| Failure | Example | HTTP Status |
|---|---|---|
| **Invalid input** | Missing task title, malformed JSON | `400 Bad Request` |
| **Missing resource** | Task ID `999` does not exist | `404 Not Found` |
| **Conflict** | Duplicate email when creating a user | `409 Conflict` |
| **Unauthorized** | User has not authenticated | `401 Unauthorized` |
| **Forbidden** | User lacks permission for this action | `403 Forbidden` |
| **Method not allowed** | Sending `DELETE` to `/tasks` | `405 Method Not Allowed` |
| **Internal failure** | Unexpected bug or database crash | `500 Internal Server Error` |

*(Authentication and authorization will be implemented in a later module; here you only need to understand how these error categories fit into API design.)*

---

## Client Errors (`4xx`) vs. Server Errors (`5xx`)

- **`4xx` means the client did something wrong:** bad JSON, missing required field, requesting an ID that does not exist, or trying to create a duplicate unique value. The client can fix the request and try again.
- **`5xx` means the server failed:** an unhandled exception, a broken SQL query, or an unreachable database. Retrying the exact same request might work once the server is fixed, but the client cannot fix it by changing the payload.

Returning `500` when a client sends bad input hides a client mistake as a server bug. Returning `200` when an error happened tricks the client into thinking the request succeeded.

---

## Catching Failures Deliberately

When handling a request, think through the failure paths in order:

1. **Routing / Method:** Does the endpoint exist? Is the HTTP method allowed? (`404` / `405`)
2. **Parsing & Validation:** Is the JSON valid and are the fields valid? (`400`)
3. **Existence & Relationships:** Does the referenced resource (e.g., `project_id`) exist? (`404` or `400`)
4. **Uniqueness / State Rules:** Does this conflict with existing data? (`409`)
5. **Unexpected Exceptions:** Catch unhandled server errors at the top level and return `500` without crashing the whole server process.

---

## Where This Shows Up

In `debugging/04-unhelpful-error-responses/`, you will see what happens when an API swallows errors or returns misleading status codes.

---

## Try It

For each scenario, pick the most accurate HTTP status code:

1. Client sends `POST /tasks` with `{"title": ""}`.
2. Client sends `GET /tasks/9999` and no task has ID `9999`.
3. Client sends `POST /users` with an email that already exists.
4. Client sends `POST /tasks` with broken JSON `{"title": "Hi"`.
5. A bug in your SQL query raises `sqlite3.OperationalError`.

---

## What You Need to Understand

- APIs encounter distinct failure types: invalid input, missing resources, conflicts, auth errors, and internal errors.
- `4xx` status codes indicate client errors; `5xx` status codes indicate server errors.
- Never return `200 OK` for an error, and never return `500` for bad client input.

---

## Checkpoint

1. What is the difference between a `400`, `404`, and `409` error?
2. What is the difference between `401 Unauthorized` and `403 Forbidden`?
3. Why is it important to distinguish `4xx` errors from `5xx` errors?
