# Filtering and Sorting

*`00-foundations/09-api-development/concepts/12-filtering-and-sorting.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do clients ask for only the records they care about, in the order they want?

---

## Filtering with Query Parameters

Instead of fetching every task and throwing away 90% in the browser, clients pass filter criteria as query parameters:

```
GET /tasks?completed=false
GET /tasks?priority=high
GET /tasks?completed=false&priority=high
```

Each query parameter narrows the collection:
- `completed=false` returns only incomplete tasks.
- `priority=high` returns only high-priority tasks.
- Combining both returns incomplete tasks that are also high priority.

---

## Sorting with Query Parameters

Clients also need control over ordering. A common convention is a `sort` parameter, where a leading `-` indicates descending order:

```
GET /tasks?sort=created_at       # oldest first (ascending)
GET /tasks?sort=-created_at      # newest first (descending)
```

---

## Combining Filtering, Sorting, and Pagination

Query parameters compose naturally on a collection endpoint:

```
GET /tasks?completed=false&priority=high&sort=-created_at&limit=20&offset=0
```

Notice the order of operations on the server:
1. **Filter** the matching rows (`WHERE completed = 0 AND priority = 'high'`).
2. **Count** the filtered total (`SELECT COUNT(*) ...`) for pagination metadata.
3. **Sort** the matching rows (`ORDER BY created_at DESC, id DESC`).
4. **Paginate** the sorted slice (`LIMIT 20 OFFSET 0`).

---

## Validating Query Parameters and Security

The server—never the client—decides how query parameters translate into SQL queries.

**Never** interpolate raw query parameter values directly into an `ORDER BY` or `WHERE` string:

```python
# DANGEROUS: SQL injection!
query = f"SELECT * FROM tasks ORDER BY {sort_param}"
```

Instead, use an explicit allowlist mapping:

```python
ALLOWED_SORTS = {
    "created_at": "created_at ASC, id ASC",
    "-created_at": "created_at DESC, id DESC",
    "priority": "priority ASC, id ASC",
    "-priority": "priority DESC, id DESC",
}
```

If the client sends `?sort=drop_table` or `?completed=maybe`, reject it with `400 Bad Request` and a clear validation error.

Provide sensible defaults when parameters are omitted (e.g., default sort `id ASC`).

---

## Where This Shows Up

In `examples/06-filtering-and-sorting/server.py`, you will see safe allowlisted sorting and parameterized `WHERE` filtering combined with pagination.

---

## Try It

Write the `GET /tasks?...` URL for:
"Show me the 10 most recently created completed tasks."

---

## What You Need to Understand

- Query parameters express filtering (`completed=false`) and sorting (`sort=-created_at`).
- Filtering, sorting, and pagination compose together on the same collection endpoint.
- Always validate query parameters and use an allowlist for `ORDER BY` columns to prevent SQL injection.
- Provide sensible defaults when query parameters are omitted.

---

## Checkpoint

1. What is the difference between filtering and sorting?
2. Why can't you pass a `sort` parameter into SQL as a `?` placeholder or f-string?
3. If you filter by `priority=high` and paginate with `limit=10`, should `total` in pagination metadata reflect all tasks or only high-priority tasks?
