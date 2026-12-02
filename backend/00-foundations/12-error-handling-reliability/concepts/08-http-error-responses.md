# HTTP Error Responses

*`00-foundations/12-error-handling-reliability/concepts/08-http-error-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How should an API communicate failures to clients without leaking sensitive internal details?

---

## Safe, Actionable Error Responses

```http
HTTP/1.1 404 Not Found
Content-Type: application/json

{
  "error": {
    "code": "TASK_NOT_FOUND",
    "message": "The requested task does not exist."
  }
}
```

Guidelines:
1. **Accurate HTTP status code:** `400` (validation/bad JSON), `404` (missing resource), `409` (conflict), `500` (unexpected server error).
2. **Consistent JSON envelope:** Always `{"error": {"code": ..., "message": ...}}` with optional `details`.
3. **Actionable for the client:** Tell them *what* they can fix (`"title": "Required"`), or for `500`, tell them it's a server error they can retry later.
4. **Never expose internals:** Never include Python tracebacks, file paths, SQL queries, or database credentials in an HTTP response.

---

## Where This Shows Up

In `debugging/03-exposed-internal-errors/`, an API leaks raw `sqlite3` error messages and tracebacks—and you fix it at the HTTP boundary.

---

## Try It

Compare returning `"sqlite3.IntegrityError: UNIQUE constraint failed: users.email"` vs. `409 {"error": {"code": "CONFLICT", "message": "Email already registered."}}`. Which one is safe and useful?

---

## What You Need to Understand

- HTTP error responses must use accurate status codes and a consistent JSON structure.
- Never leak stack traces, SQL, or secrets in client responses.

---

## Checkpoint

1. What information should a `500` response contain—and what must it omit?
2. Why should client errors use machine-readable `code` strings alongside human-readable `message` strings?
