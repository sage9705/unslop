# Exercise 07: Implement Filtering

*`00-foundations/09-api-development/exercises/07-implement-filtering/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Clients need to retrieve specific subsets of tasks in a chosen order without downloading everything.

## What You Need to Build

Extend your SQLite-backed `GET /tasks` endpoint to support:

1. **Filtering:**
   - `?completed=true` or `?completed=false`
   - `?priority=low|medium|high`
   - Combining both filters together
2. **Sorting:**
   - `?sort=created_at`, `?sort=-created_at`, `?sort=id`, `?sort=-id`
   - Use an explicit allowlist mapping to SQL `ORDER BY` clauses (never interpolate user input into SQL).
3. **Combined pagination:**
   - `total` in `pagination` must reflect the count of **filtered** rows, not the whole table.
4. **Validation:**
   - Reject invalid `completed`, `priority`, or `sort` values with `400 INVALID_QUERY`.

## Concepts You'll Need

- [`12-filtering-and-sorting.md`](../../concepts/12-filtering-and-sorting.md)
- [`11-pagination.md`](../../concepts/11-pagination.md)

## Verify

```bash
curl "http://localhost:8000/tasks?completed=false&priority=high&sort=-created_at&limit=5"
curl -i "http://localhost:8000/tasks?sort=title;DROP%20TABLE%20tasks"
```

Confirm the first returns matching high-priority incomplete tasks newest-first, and the second returns `400`.
