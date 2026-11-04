# Pagination

*`00-foundations/09-api-development/concepts/11-pagination.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when `GET /tasks` has 50,000 tasks in the database?

---

## Why Collections Need Pagination

Returning 50,000 records in a single HTTP response causes problems everywhere:

- **Database:** Slow query and high memory usage.
- **Server:** Serializing 50,000 JSON objects blocks the server.
- **Network:** Megabytes of data sent over the wire.
- **Client:** A browser or mobile app only displays 20 items on screen anyway.

**Pagination** solves this by returning one slice ("page") of the collection at a time.

---

## Limit and Offset Pagination

The most common introductory approach uses two query parameters: `limit` and `offset`.

```
GET /tasks?limit=20&offset=40
```

- **`limit=20`**: return at most 20 tasks.
- **`offset=40`**: skip the first 40 tasks, so return tasks 41 through 60.

In SQL, this maps directly to:

```sql
SELECT id, title, completed
FROM tasks
ORDER BY id
LIMIT ? OFFSET ?;
```

Always include an explicit `ORDER BY` when paginating. Without `ORDER BY`, the database does not guarantee row order between requests, which can cause duplicate or missing items across pages.

---

## Page and Page Size

Some APIs expose `page` and `page_size` instead of `offset` and `limit`:

```
GET /tasks?page=3&page_size=20
```

Under the hood, `offset = (page - 1) * page_size` (so page 3 with size 20 has `offset = 40`).

---

## Pagination Metadata in Responses

Clients need to know whether more pages exist. Return metadata alongside the items:

```json
{
  "items": [
    { "id": 41, "title": "Write tests", "completed": false }
  ],
  "pagination": {
    "limit": 20,
    "offset": 40,
    "total": 125,
    "has_next": true
  }
}
```

- **`total`**: total matching records in the database.
- **`has_next`**: `offset + len(items) < total` (or `next_offset` / `next_page`).

---

## Sensible Defaults and Maximums

Never let a client request `limit=1000000`. Set:
- a **default** (e.g., `limit=20`, `offset=0`),
- a **maximum** (e.g., `limit <= 100`),
- validation rejecting negative `offset` or non-positive `limit` with `400 Bad Request`.

*(Cursor-based pagination is another approach used for very large or fast-changing feeds; we will cover it later.)*

---

## Where This Shows Up

In `examples/05-pagination/server.py`, you will see limit/offset validation, `ORDER BY`, `COUNT(*)`, and pagination metadata in action.

---

## Try It

If a table has 55 tasks and a client requests `GET /tasks?limit=20&offset=40`:

1. How many items are returned?
2. What is `total`?
3. What is `has_next`?

---

## What You Need to Understand

- Returning unbounded collections hurts performance for server, network, and client.
- `limit` controls page size; `offset` (or `page`) controls where the slice starts.
- Always pair `LIMIT`/`OFFSET` with `ORDER BY` so pages stay consistent.
- Return pagination metadata (`total`, `limit`, `offset`, `has_next`) and enforce default/max limits.

---

## Checkpoint

1. What does `GET /tasks?limit=10&offset=20` ask the server for?
2. Why must paginated SQL queries include `ORDER BY`?
3. Why should the server enforce a maximum `limit`?
