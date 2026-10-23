# Exercise: Handle Different Methods

*`00-foundations/06-first-server/exercises/06-handle-different-methods/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a server that handles GET, PUT, and DELETE on `/products/<id>`.

## What You Need to Build

1. `GET /products/<id>` returns one product, status 200, or 404.
2. `PUT /products/<id>` reads a JSON body, replaces the product, returns it with status 200, or 404.
3. `DELETE /products/<id>` removes the product, returns status 204 with no body, or 404.
4. Parse the id from the path parameter.

## Concepts You'll Need

- [`06-http-methods.md`](../../concepts/06-http-methods.md)
- [`07-http-status-codes.md`](../../concepts/07-http-status-codes.md)
- [`11-query-and-path-parameters.md`](../../concepts/11-query-and-path-parameters.md)
- [`12-routing.md`](../../concepts/12-routing.md)

## Self Check

```bash
curl http://localhost:8000/products/1
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":5.00}'
curl -X DELETE http://localhost:8000/products/1
```

GET returns product; PUT returns updated product with 200; DELETE returns 204.

## Verify

Run from inside the folder:

```bash
curl -v -X DELETE http://localhost:8000/products/1
```

Status 204, no body.
