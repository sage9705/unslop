# Example 04: Consistent API Errors

*`00-foundations/12-error-handling-reliability/examples/04-consistent-api-errors/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

An HTTP server that maps domain exceptions (`ValidationError`, `NotFoundError`, `ConflictError`) and unexpected exceptions to safe, consistent JSON error responses without leaking stack traces.

## How to Run

```bash
python server.py
```

```bash
curl -i http://localhost:8000/tasks/999
curl -i http://localhost:8000/crash
```
