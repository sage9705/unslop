# Exercise: Build a Well-Behaved HTTP API

*`00-foundations/08-http-deep-dive/exercises/10-build-a-well-behaved-http-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Combine everything: a full product API with correct methods, status codes, headers, cookies, caching, and content negotiation.

## What You Need to Build

A single `server.py` with:

1. `GET /products`: list products (JSON, 200, `Cache-Control`, `ETag`).
2. `GET /products/<id>`: read one product (JSON, 200 or 404).
3. `POST /products`: create from JSON body (201 with `Location`, or 400).
4. `PUT /products/<id>`: replace a product (200 or 404).
5. `PATCH /products/<id>`: partial update (200 or 404).
6. `DELETE /products/<id>`: remove (204 or 404).
7. Content negotiation via `Accept` header.
8. Cookies for sessions.
9. Correct `Content-Type` on all responses.

## Concepts You'll Need

All concepts from `01-revisiting-http.md` through `17-the-complete-http-lifecycle.md`.

## Self Check

```bash
curl -v http://localhost:8000/products
```

Returns 200 with JSON, `Cache-Control`, and `ETag`.

## Verify

Run from inside the folder:

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Returns 201 with `Location` header.
