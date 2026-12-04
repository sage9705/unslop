# Example 03: Safe Error Responses

*`00-foundations/13-application-security/examples/03-safe-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates returning safe `500` JSON errors with `X-Content-Type-Options: nosniff` while keeping internal tracebacks strictly in server logs.

## How to Run

```bash
python server.py
```

```bash
curl -i http://localhost:8000/boom
```
