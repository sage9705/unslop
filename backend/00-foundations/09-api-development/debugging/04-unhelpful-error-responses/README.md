# Debugging 04: Unhelpful Error Responses

*`00-foundations/09-api-development/debugging/04-unhelpful-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When something fails in our API, clients either get `200 OK` with `{\"error\": \"bad\"}`, a plain-text `500`, or a raw Python traceback!"

## Reproduce It

Start the broken server:

```bash
python server.py
```

Run these requests:

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"title":""}'
curl -i http://localhost:8000/tasks/999
curl -i http://localhost:8000/boom
```

## Expected Behavior

- Validation errors return `400` with `{"error": {"code": "VALIDATION_ERROR", "message": "...", "details": {"title": "..."}}}`.
- Missing resources return `404` with `{"error": {"code": "NOT_FOUND", "message": "..."}}`.
- Unexpected server exceptions log the traceback on the server and return `500` with `{"error": {"code": "INTERNAL_ERROR", "message": "An unexpected error occurred."}}`.

## Investigate

1. Check the status code returned when `title` is empty (`200` vs. `400`).
2. Check the shape of the `404` response.
3. Check what `/boom` sends back to the client when an exception occurs.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Write a single `_send_error(status_code, code, message, details=None)` helper and use `traceback.print_exc()` on the server instead of `traceback.format_exc()` in the HTTP body.

</details>

## Self Check

All three requests return `400`, `404`, and `500` respectively, each with `Content-Type: application/json` and the uniform `{"error": {...}}` envelope.
