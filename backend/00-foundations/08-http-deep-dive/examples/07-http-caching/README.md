# Example: HTTP Caching

*`00-foundations/08-http-deep-dive/examples/07-http-caching/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns `Cache-Control` and `ETag` headers, and responds with `304 Not Modified` when the client sends `If-None-Match`.

## Concepts It Demonstrates

- [`14-http-caching.md`](../../concepts/14-http-caching.md), HTTP caching

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/products
curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/products
```

## Sample Output

First request:
```
HTTP/1.1 200 OK
Cache-Control: max-age=60
ETag: "v1"

[{"id":1,"name":"Rice bag","price":25.50}]
```

Second request with `If-None-Match`:
```
HTTP/1.1 304 Not Modified
Cache-Control: max-age=60
ETag: "v1"
```

## Try Changing

- Change the ETag and confirm the server returns 200 again.
- Add `Cache-Control: no-cache` to force validation every time.
- Add `Cache-Control: no-store` to prevent caching entirely.
