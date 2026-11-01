# Exercise: Implement Request Validation

*`00-foundations/08-http-deep-dive/exercises/06-implement-request-validation/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Validate request bodies and return 400 for invalid input.

## What You Need to Build

Build a server that:

1. `POST /products` reads a JSON body with `name` and `price`.
2. Validates: both fields present, `name` is non-empty, `price` is a positive number.
3. Returns 400 with `{"error": "..."}` for invalid input.
4. Returns 201 with the created product for valid input.

## Concepts You'll Need

- [`07-request-and-response-bodies.md`](../../concepts/07-request-and-response-bodies.md)
- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)

## Self Check

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Returns 201.

## Verify

Run from inside the folder:

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":-5}' -H "Content-Type: application/json"
```

Returns 400.
