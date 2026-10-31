# Example: Inspect an HTTP Response

*`00-foundations/08-http-deep-dive/examples/02-inspect-an-http-response/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns different status codes and headers so you can inspect responses with `curl -v` and `curl -I`.

## Concepts It Demonstrates

- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md), status codes
- [`06-http-headers.md`](../../concepts/06-http-headers.md), headers
- [`14-http-caching.md`](../../concepts/14-http-caching.md), caching headers

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/200
curl -v http://localhost:8000/404
curl -I http://localhost:8000/200
```

## Sample Output

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 16
Cache-Control: max-age=60

{"status": "ok"}
```

## Try Changing

- Add a `Cache-Control` header to responses.
- Add an `ETag` header.
- Return a 204 with no body for DELETE.
