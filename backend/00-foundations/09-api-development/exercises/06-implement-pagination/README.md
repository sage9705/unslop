# Exercise 06: Implement Pagination

*`00-foundations/09-api-development/exercises/06-implement-pagination/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Returning an entire collection in one response does not scale. Add predictable pagination to a SQLite-backed `GET /tasks` endpoint.

## What You Need to Build

1. Seed a SQLite database with at least 35 tasks.
2. Support `limit` (default `10`, min `1`, max `50`) and `offset` (default `0`, min `0`).
3. Always use `ORDER BY id ASC` in the SQL query so page boundaries never shift.
4. Return:
   ```json
   {
     "items": [...],
     "pagination": {
       "limit": 10,
       "offset": 0,
       "total": 35,
       "has_next": true
     }
   }
   ```
5. Return `400 INVALID_QUERY` if `limit` or `offset` is non-numeric or out of range.

## Concepts You'll Need

- [`11-pagination.md`](../../concepts/11-pagination.md)

## Verify

```bash
curl "http://localhost:8000/tasks?limit=10&offset=0"
curl "http://localhost:8000/tasks?limit=10&offset=30"
curl -i "http://localhost:8000/tasks?limit=200"
```

Confirm page 1 has 10 items with `has_next: true`, page 4 (`offset=30`) has 5 items with `has_next: false`, and `limit=200` returns `400`.
