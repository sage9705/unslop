# Debugging 02: Sensitive Information Exposure

*`00-foundations/13-application-security/debugging/02-sensitive-information-exposure/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"`GET /users/1` works, but it is returning `password_hash` and `reset_token` in the JSON response!"

## Reproduce It

```bash
python server.py
```

```bash
curl http://localhost:8000/users/1
```

## Expected Behavior

`GET /users/1` should return only safe public user fields (`id`, `name`, `email`) and never `password_hash` or `reset_token`.

## Investigate

1. Check the SQL query and serialization in [`server.py`](./server.py).
2. Notice `SELECT * FROM users` followed by `dict(row)`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Select only `id, name, email` in the SQL query and build the response dictionary explicitly.

</details>

## Self Check

`curl http://localhost:8000/users/1` returns `{"id": 1, "name": "Ada", "email": "ada@example.com"}` with no `password_hash` or `reset_token`.
