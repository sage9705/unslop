# Simple Routing

*`00-foundations/06-first-server/examples/06-simple-routing/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that routes by method and path: `GET /products` lists products, `GET /products/<id>` returns one product, `POST /products` creates one, unknown paths return 404.

## Concepts It Demonstrates

- [`11-query-and-path-parameters.md`](../../concepts/11-query-and-path-parameters.md)
- [`12-routing.md`](../../concepts/12-routing.md)
- [`14-python-http-server.md`](../../concepts/14-python-http-server.md)

## How to Run

```bash
python server.py
```

Then:

```bash
curl http://localhost:8000/products
curl http://localhost:8000/products/1
curl http://localhost:8000/products/999
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}'
```

## Sample Output

```
[{"id": 1, "name": "Rice bag", "price": 25.50}]
{"id": 1, "name": "Rice bag", "price": 25.50}
404 Not Found
Created product, status 201
```

## Try Changing

- Add route parameters: extract the id from `/products/<id>`.
- Add `PUT /products/<id>` and `DELETE /products/<id>`.
- Return 404 for unknown paths instead of crashing.
