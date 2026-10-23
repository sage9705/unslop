# Exercise: Build a Simple API

*`00-foundations/06-first-server/exercises/07-build-a-simple-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Combine everything: a full product API with GET, POST, PUT, DELETE, JSON, status codes, and routing.

## What You Need to Build

A single `server.py` with:

1. `GET /products`: list all products (JSON, 200).
2. `GET /products/<id>`: read one product (JSON, 200 or 404).
3. `POST /products`: create a product from JSON body (201 or 400).
4. `PUT /products/<id>`: replace a product (200 or 404).
5. `DELETE /products/<id>`: remove a product (204 or 404).
6. In-memory product list.
7. Correct `Content-Type` and `Content-Length` on all responses.

## Concepts You'll Need

All concepts from `01-why-programs-communicate.md` through `14-python-http-server.md`.

## Self Check

```bash
curl http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}'
curl http://localhost:8000/products/1
curl -X DELETE http://localhost:8000/products/1
```

Each returns the expected status code and body.

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/products
```

Status 200, `Content-Type: application/json`, body is a JSON array.
