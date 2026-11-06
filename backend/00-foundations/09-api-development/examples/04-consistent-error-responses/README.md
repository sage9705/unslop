# Example 04: Consistent Error Responses

*`00-foundations/09-api-development/examples/04-consistent-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Uses a single error-formatting helper so every `400`, `404`, `405`, `409`, and `500` response follows the exact same JSON envelope:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The request contains invalid data.",
    "details": {
      "email": "This field is required."
    }
  }
}
```

## Concepts It Demonstrates

- [`09-error-handling.md`](../../concepts/09-error-handling.md)
- [`10-api-error-responses.md`](../../concepts/10-api-error-responses.md)

## How to Run

```bash
python server.py
```

Trigger different error categories:

```bash
# 400 Validation error
curl -i -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"email":""}'

# 409 Conflict (duplicate email)
curl -i -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"name":"Ada","email":"ada@example.com"}'
curl -i -X POST http://localhost:8000/users -H "Content-Type: application/json" -d '{"name":"Ada 2","email":"ada@example.com"}'

# 404 Missing resource
curl -i http://localhost:8000/users/999

# 405 Method not allowed
curl -i -X DELETE http://localhost:8000/users
```

## Try Changing

- Add a `GET /crash` route that raises `RuntimeError` and verify it logs on the server while returning a clean `500 INTERNAL_ERROR` without a stack trace.
