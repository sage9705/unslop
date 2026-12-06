# Example 09: Authentication Dependencies

*`00-foundations/14-authentication-authorization/examples/09-authentication-dependencies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Protects multiple HTTP endpoints using one shared `_require_authenticated_user()` helper instead of duplicating session checks in every route.

## How to Run

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks
curl -i -H "Cookie: session_id=demo-valid-token" http://localhost:8000/tasks
```
