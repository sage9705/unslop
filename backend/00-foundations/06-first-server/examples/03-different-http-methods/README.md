# Different HTTP Methods

*`00-foundations/06-first-server/examples/03-different-http-methods/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that handles GET, POST, PUT, PATCH, and DELETE on `/products`, returning a different response for each method.

## Concepts It Demonstrates

- [`06-http-methods.md`](../../concepts/06-http-methods.md)
- [`07-http-status-codes.md`](../../concepts/07-http-status-codes.md)
- [`12-routing.md`](../../concepts/12-routing.md)

## How to Run

```bash
python server.py
```

Then:

```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea"}'
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":5.00}'
curl -X DELETE http://localhost:8000/products/1
```

## Sample Output

```
GET /products -> list of products
POST /products -> created, status 201
PUT /products/1 -> updated, status 200
DELETE /products/1 -> deleted, status 204
```

## Try Changing

- Return 201 for POST with the created resource in the body.
- Return 204 for DELETE with no body.
- Add PATCH handling for partial updates.
