# API Testing

*`00-foundations/11-testing/concepts/08-api-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you test an HTTP API the way an actual client experiences it?

---

## Testing Externally Observable Behavior

**API testing** sends real HTTP requests to your server and checks the HTTP responses:

```
HTTP Client (urllib / http.client)
     |
     | POST /tasks
     v
Python API
     |
     v
Application Logic
     |
     v
Database
     |
     v
HTTP Response (status, headers, JSON body)
```

Unlike a unit test, an API test verifies the full contract (`09-api-development`):
- Status codes (`201`, `400`, `404`, `204`)
- Headers (`Content-Type: application/json`, `Location`)
- JSON response shapes and error envelopes
- Validation errors and missing-resource handling

In Python, you can start `HTTPServer(("localhost", 0), Handler)` on a background thread (port `0` lets the OS pick a free port!) and send requests with `urllib.request` or `http.client`.

---

## Where This Shows Up

In `examples/05-testing-api-behavior/`, the test suite starts the HTTP server on an ephemeral port, sends `POST /tasks` and `GET /tasks`, and asserts on status codes, headers, and JSON payloads.

---

## Try It

Run `python -m unittest discover -s tests` inside `examples/05-testing-api-behavior/`.

---

## What You Need to Understand

- API tests verify externally observable HTTP behavior (status codes, headers, JSON bodies).
- They catch routing bugs, header mistakes, and JSON serialization errors that unit tests don't see.

---

## Checkpoint

1. What does an API test check that a unit test on `create_task()` does not?
2. Why is `("localhost", 0)` useful when starting a test HTTP server?
