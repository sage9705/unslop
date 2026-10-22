# Returning JSON

*`00-foundations/06-first-server/examples/04-returning-json/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns product data as JSON with the correct `Content-Type: application/json` header.

## Concepts It Demonstrates

- [`08-http-headers.md`](../../concepts/08-http-headers.md)
- [`10-json-over-http.md`](../../concepts/10-json-over-http.md)
- [`14-python-http-server.md`](../../concepts/14-python-http-server.md)

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/products
```

## Sample Output (response headers)

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 52

[{"id": 1, "name": "Rice bag", "price": 25.50, "stock": 40}]
```

## Try Changing

- Add `Content-Length` header computed from the body length.
- Return a single product as JSON for `GET /products/1`.
- Return 404 when the product is not found.
