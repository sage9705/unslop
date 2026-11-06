# Example 05: Pagination

*`00-foundations/09-api-development/examples/05-pagination/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates `limit` and `offset` pagination over 50 seeded tasks, with parameter validation, default/max limits, and pagination metadata (`total`, `has_next`).

## Concepts It Demonstrates

- [`11-pagination.md`](../../concepts/11-pagination.md)
- [`08-response-design.md`](../../concepts/08-response-design.md)

## How to Run

```bash
python server.py
```

Test different pages:

```bash
curl "http://localhost:8000/tasks"
curl "http://localhost:8000/tasks?limit=10&offset=0"
curl "http://localhost:8000/tasks?limit=10&offset=40"
curl "http://localhost:8000/tasks?limit=500"
```

## Try Changing

- Add support for `page` and `page_size` query parameters alongside `limit` and `offset`.
- Include a `next_offset` field in `pagination` when `has_next` is `true` (and `null` otherwise).
