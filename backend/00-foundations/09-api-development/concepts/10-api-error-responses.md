# API Error Responses

*`00-foundations/09-api-development/concepts/10-api-error-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

Once your API knows an error happened, how should it format the response so clients can actually use it?

---

## A Predictable Error Structure

Compare two error responses:

**Unhelpful:**
```
Error: bad input
```
(plain text, no structure, no field info)

**Predictable and Useful:**
```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid data.",
    "details": {
      "title": "This field is required.",
      "priority": "Must be one of: low, medium, high."
    }
  }
}
```

---

## Anatomy of a Good Error Response

1. **HTTP Status Code:** `400`, `404`, `409`, or `500` in the HTTP status line.
2. **`code` (Machine-readable):** A stable, uppercase identifier like `VALIDATION_ERROR`, `NOT_FOUND`, `CONFLICT`, or `INTERNAL_ERROR`. Client programs can check `error.code` reliably without parsing English sentences.
3. **`message` (Human-readable):** A clear summary for developers reading the response.
4. **`details` (Optional field-level info):** Tells the client *which* fields failed validation and *why*, so a UI form can highlight the exact input box.

---

## Never Expose Internal Stack Traces

In development, Python tracebacks are helpful in your **server logs**. In an **API response**, they are dangerous and unhelpful:

```json
{
  "error": "Traceback (most recent call last): File \"/app/db.py\", line 42, in insert_task..."
}
```

Exposing stack traces leaks file paths, library versions, and SQL queries to anyone calling your API. Instead:

- Log the full traceback on the server.
- Return a clean `500` JSON response to the client:

```json
{
  "error": {
    "code": "INTERNAL_ERROR",
    "message": "An unexpected error occurred."
  }
}
```

---

## Consistency Across All Endpoints

Every error from your API—whether from `/users`, `/projects`, or `/tasks`—should use the exact same JSON error envelope. Write one helper function like `send_error(status, code, message, details=None)` and use it everywhere.

---

## Where This Shows Up

In `examples/04-consistent-error-responses/server.py`, every `400`, `404`, `405`, and `409` response goes through a single error-formatting helper.

---

## Try It

Write the JSON error body (with `code`, `message`, and `details`) for a `404 Not Found` when a client requests `GET /projects/99`.

---

## What You Need to Understand

- Clients rely on a predictable JSON error structure across every endpoint.
- Include an accurate HTTP status code, a machine-readable `code`, a human-readable `message`, and optional `details`.
- Never return raw stack traces or internal SQL errors in API responses; log them on the server instead.

---

## Checkpoint

1. Why include both `code` (`"VALIDATION_ERROR"`) and `message` in an error response?
2. What is the purpose of `details` in a validation error?
3. Why should stack traces be logged on the server rather than sent in HTTP responses?
