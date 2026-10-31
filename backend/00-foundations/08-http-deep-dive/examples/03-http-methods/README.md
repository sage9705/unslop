# Example: HTTP Methods

*`00-foundations/08-http-deep-dive/examples/03-http-methods/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that handles GET, POST, PUT, PATCH, and DELETE on `/products`, returning the correct status code for each method.

## Concepts It Demonstrates

- [`04-http-methods-and-semantics.md`](../../concepts/04-http-methods-and-semantics.md), methods
- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md), status codes
- [`10-safe-and-idempotent-methods.md`](../../concepts/10-safe-and-idempotent-methods.md), safe and idempotent

## How to Run

```bash
python server.py
```

Then:

```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}' -H "Content-Type: application/json"
curl -X DELETE http://localhost:8000/products/1
```

## Sample Output

```
GET /products -> 200 with product list
POST /products -> 201 Created with new product
PUT /products/1 -> 200 OK with updated product
DELETE /products/1 -> 204 No Content
```

## Try Changing

- Return 201 for POST with the created resource and a `Location` header.
- Return 204 for DELETE with no body.
- Return 405 Method Not Allowed for unsupported methods.
