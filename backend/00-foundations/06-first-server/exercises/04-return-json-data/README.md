# Exercise: Return JSON Data

*`00-foundations/06-first-server/exercises/04-return-json-data/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a server that returns product data as JSON, with correct status codes and headers.

## What You Need to Build

1. Keep an in-memory list of products (id, name, price, stock).
2. `GET /products` returns all products as JSON, status 200, `Content-Type: application/json`.
3. `GET /products/<id>` returns one product as JSON, status 200, or 404 if not found.
4. All responses include `Content-Length`.

## Concepts You'll Need

- [`07-http-status-codes.md`](../../concepts/07-http-status-codes.md)
- [`08-http-headers.md`](../../concepts/08-http-headers.md)
- [`10-json-over-http.md`](../../concepts/10-json-over-http.md)
- [`11-query-and-path-parameters.md`](../../concepts/11-query-and-path-parameters.md)

## Self Check

```bash
curl http://localhost:8000/products
curl http://localhost:8000/products/1
curl http://localhost:8000/products/999
```

First two return products; third returns 404.

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/products/1
```

Status 200, `Content-Type: application/json`, body is one product.
