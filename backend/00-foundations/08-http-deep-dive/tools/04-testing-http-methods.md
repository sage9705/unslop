# Tool: Testing HTTP Methods

*`00-foundations/08-http-deep-dive/tools/04-testing-http-methods.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows how to test each HTTP method using `curl -X` and `-d`.

## The Command

```bash
curl -X <METHOD> <url>
curl -X <METHOD> -d '<body>' -H "Content-Type: application/json" <url>
```

Examples:
```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}' -H "Content-Type: application/json"
curl -X PATCH http://localhost:8000/products/1 -d '{"price":4.50}' -H "Content-Type: application/json"
curl -X DELETE http://localhost:8000/products/1
```

## What to Look For

- `-X` sets the method.
- `-d` sends a body (for POST, PUT, PATCH).
- `-H "Content-Type: application/json"` tells the server the body is JSON.
- Watch the status code: 200, 201, 204, 400, 404, 405.

## Sample Output

```
< HTTP/1.1 201 Created
< Content-Type: application/json
< Location: /products/3
<
{"id": 3, "name": "Tea", "price": 4.00, "stock": 50}
```

## Try It

1. `curl -X GET ...`: read a resource.
2. `curl -X POST ... -d '...'`: create a resource.
3. `curl -X PUT ... -d '...'`: replace a resource.
4. `curl -X PATCH ... -d '...'`: partially update a resource.
5. `curl -X DELETE ...`: remove a resource.

## Concepts

- [`04-http-methods-and-semantics.md`](../../concepts/04-http-methods-and-semantics.md)
- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)
- [`10-safe-and-idempotent-methods.md`](../../concepts/10-safe-and-idempotent-methods.md)
