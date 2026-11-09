# Debugging 05: Pagination Errors

*`00-foundations/09-api-development/debugging/05-pagination-errors/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When clients page through `/tasks?page=1&limit=5` and `/tasks?page=2&limit=5`, tasks are duplicated or skipped, `total` only counts the current page, and negative `limit` values crash the query!"

## Reproduce It

Start the broken server:

```bash
python server.py
```

Run these requests:

```bash
curl "http://localhost:8000/tasks?page=1&limit=5"
curl "http://localhost:8000/tasks?page=2&limit=5"
curl -i "http://localhost:8000/tasks?page=1&limit=-3"
```

## Expected Behavior

- Page 1 (`page=1&limit=5`) returns tasks 1–5; Page 2 (`page=2&limit=5`) returns tasks 6–10 with no duplicates or gaps.
- `total` reflects all matching tasks (`12`), not `len(items)`.
- Invalid `page` (< 1) or `limit` (< 1 or > 100) returns `400`.
- Results use a deterministic `ORDER BY id ASC`.

## Investigate

1. Check how `offset` is calculated from `page` and `limit` in `server.py`.
2. Check how `total` is computed.
3. Check whether `ORDER BY` is present and whether `page`/`limit` are validated.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`offset` should be `(page - 1) * limit`, not `page * limit - 1`. Use `SELECT COUNT(*) FROM tasks` for `total`, add `ORDER BY id ASC`, and validate `page >= 1` and `1 <= limit <= 100`.

</details>

## Self Check

Page 1 returns IDs 1–5 with `total: 12`, Page 2 returns IDs 6–10 with `total: 12`, and `limit=-3` returns `400`.
