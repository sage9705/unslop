# Example 06: Filtering and Sorting

*`00-foundations/09-api-development/examples/06-filtering-and-sorting/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates filtering (`completed`, `priority`) and allowlisted sorting (`sort=created_at`, `sort=-created_at`, `sort=priority`, `sort=-priority`) backed by SQLite parameterized queries.

## Concepts It Demonstrates

- [`12-filtering-and-sorting.md`](../../concepts/12-filtering-and-sorting.md)
- [`11-pagination.md`](../../concepts/11-pagination.md)

## How to Run

```bash
python server.py
```

Test filtering and sorting:

```bash
curl "http://localhost:8000/tasks?completed=false"
curl "http://localhost:8000/tasks?priority=high&sort=-created_at"
curl "http://localhost:8000/tasks?completed=false&priority=high&sort=created_at&limit=5&offset=0"
curl "http://localhost:8000/tasks?sort=invalid_column"
```

## Try Changing

- Add a `title` substring search filter (e.g., `?search=sql`) using a parameterized `LIKE` query.
