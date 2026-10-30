# Tool: Inspecting Responses

*`00-foundations/08-http-deep-dive/tools/02-inspecting-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows exactly what an HTTP server returns: the status line, headers, and body, using `curl -v` and `curl -I`.

## The Command

```bash
curl -v <url>
curl -I <url>
```

Examples:
```bash
curl -v http://localhost:8000/products
curl -I http://localhost:8000/products
```

## What to Look For

Lines starting with `<` are the response:
- The first `<` line is the status line (`HTTP/1.1 200 OK`).
- The rest are response headers (`Content-Type`, `Content-Length`, `Cache-Control`, `Set-Cookie`, `Location`).
- A blank line separates headers from body.
- `curl -I` shows only headers (HEAD request), no body.

## Sample Output

```
< HTTP/1.1 200 OK
< Content-Type: application/json
< Content-Length: 52
< Cache-Control: max-age=60
<
[{"id":1,"name":"Rice bag","price":25.50,"stock":40}]
```

## Try It

1. `curl -v http://localhost:8000/products`: see the full response.
2. `curl -I http://localhost:8000/products`: see headers only.
3. `curl -v http://localhost:8000/products/999`: see a 404 response.

## Concepts

- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)
- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`14-http-caching.md`](../../concepts/14-http-caching.md)
