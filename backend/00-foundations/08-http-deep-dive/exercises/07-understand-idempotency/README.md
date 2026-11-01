# Exercise: Understand Idempotency

*`00-foundations/08-http-deep-dive/exercises/07-understand-idempotency/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Demonstrate idempotency: sending the same request multiple times has the same effect.

## What You Need to Build

Build a server that:

1. `PUT /products/<id>` replaces a product. Sending it twice has the same effect as once.
2. `DELETE /products/<id>` removes a product. Sending it twice returns 404 the second time (idempotent effect).
3. `POST /products` creates a product. Sending it twice creates two products (not idempotent).

Demonstrate each with `curl`.

## Concepts You'll Need

- [`10-safe-and-idempotent-methods.md`](../../concepts/10-safe-and-idempotent-methods.md)

## Self Check

```bash
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}' -H "Content-Type: application/json"
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}' -H "Content-Type: application/json"
```

Both return 200 with the same product (one update, not two).

## Verify

Run from inside the folder:

```bash
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Both return 201 with different IDs (two creations).
