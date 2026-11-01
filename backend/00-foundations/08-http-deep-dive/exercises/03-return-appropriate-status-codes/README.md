# Exercise: Return Appropriate Status Codes

*`00-foundations/08-http-deep-dive/exercises/03-return-appropriate-status-codes/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Return the correct status code for each scenario: success, created, deleted, bad input, not found, conflict, server error.

## What You Need to Build

Build a server that:

1. Returns 200 for successful GET.
2. Returns 201 for successful POST (with `Location` header).
3. Returns 204 for successful DELETE (no body).
4. Returns 400 for malformed JSON or missing fields.
5. Returns 404 for a missing resource.
6. Returns 409 for a conflict (e.g. duplicate product).
7. Returns 500 for a handler crash.

## Concepts You'll Need

- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)

## Self Check

```bash
curl -v http://localhost:8000/products/999
```

Should return 404.

## Verify

Run from inside the folder:

```bash
curl -v -X POST http://localhost:8000/products -d 'not json'
```

Should return 400.
