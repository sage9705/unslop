# Exercise 05: Design Error Responses

*`00-foundations/09-api-development/exercises/05-design-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

An API that returns plain text errors or inconsistent JSON shapes makes client error handling painful.

## What You Need to Build

Add a single `_send_error(status_code, code, message, details=None)` helper to your server and route every error through it:

```json
{
  "error": {
    "code": "...",
    "message": "...",
    "details": {}
  }
}
```

Ensure the following cases all use this envelope:
1. Malformed JSON → `400` (`INVALID_JSON`)
2. Field validation errors → `400` (`VALIDATION_ERROR`, with field-level `details`)
3. Missing resource → `404` (`NOT_FOUND`)
4. Unsupported HTTP method on a valid path → `405` (`METHOD_NOT_ALLOWED`, with `Allow` header)
5. Duplicate unique resource (e.g., duplicate user email) → `409` (`CONFLICT`)
6. Unexpected exception → `500` (`INTERNAL_ERROR`, logging the traceback on the server only)

## Concepts You'll Need

- [`09-error-handling.md`](../../concepts/09-error-handling.md)
- [`10-api-error-responses.md`](../../concepts/10-api-error-responses.md)

## Verify

Trigger each of the 6 error cases with `curl -i` and confirm every response has `Content-Type: application/json`, the right status code, and the same `{"error": {"code": ..., "message": ...}}` structure.
