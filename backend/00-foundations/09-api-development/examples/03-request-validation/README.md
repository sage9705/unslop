# Example 03: Request Validation

*`00-foundations/09-api-development/examples/03-request-validation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates validating incoming JSON requests at the API boundary: checking JSON syntax, required fields, types, string lengths, and allowed enum values.

## Concepts It Demonstrates

- [`07-request-validation.md`](../../concepts/07-request-validation.md)
- [`08-response-design.md`](../../concepts/08-response-design.md)

## How to Run

```bash
python server.py
```

Test valid and invalid payloads:

```bash
# Valid
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" \
  -d '{"title":"Learn validation","priority":"high","completed":false}'

# Invalid JSON
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" \
  -d '{"title":'

# Invalid application data (valid JSON, bad fields)
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" \
  -d '{"title":"   ","priority":"urgent","completed":"maybe"}'
```

## Try Changing

- Add a `max_length` check of 100 characters on `title`.
- Add an optional `description` field that must be a string if provided.
