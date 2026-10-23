# Exercise: Accept User Input

*`00-foundations/06-first-server/exercises/05-accept-user-input/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a server that accepts user input via POST with a JSON body.

## What You Need to Build

1. `POST /products` reads a JSON body with `name` and `price`.
2. Validates: both fields present, price is a positive number.
3. Adds the product to the in-memory list with a new id.
4. Returns the created product as JSON, status 201, `Content-Type: application/json`.
5. Invalid input returns 400 with `{"error": "..."}`.

## Concepts You'll Need

- [`09-request-bodies.md`](../../concepts/09-request-bodies.md)
- [`10-json-over-http.md`](../../concepts/10-json-over-http.md)
- [`07-http-status-codes.md`](../../concepts/07-http-status-codes.md)

## Self Check

```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Tea", "price": 4.00}'
```

Returns status 201 and the created product.

## Verify

Run from inside the folder:

```bash
curl -v -X POST http://localhost:8000/products -d '{"name": "Tea", "price": 4.00}'
```

Status 201, `Content-Type: application/json`, body is the created product with an id.
