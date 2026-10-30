# Tool: Working with HTTP Headers

*`00-foundations/08-http-deep-dive/tools/03-working-with-http-headers.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows how to add, read, and test HTTP headers using `curl -H`.

## The Command

```bash
curl -H "Name: Value" <url>
```

Examples:
```bash
curl -v -H "Accept: application/json" http://localhost:8000/products/1
curl -v -H "Content-Type: application/json" -d '{"name":"Tea"}' http://localhost:8000/products
curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/products
```

## What to Look For

- `-H` adds or replaces a request header.
- Multiple `-H` flags add multiple headers.
- The server reads request headers to decide how to handle the request.
- The server sets response headers with `send_header` (Python) or equivalent.

## Sample Output

Request:
```
> Accept: application/json
```

Response:
```
< Content-Type: application/json
< Set-Cookie: session=abc123
```

## Try It

1. `curl -v -H "Accept: application/json" ...`: request JSON.
2. `curl -v -H "Content-Type: application/json" -d '...' ...`: send JSON body.
3. `curl -v -H "If-None-Match: \"v1\"" ...`: validate a cache.
4. `curl -v -H "Cookie: session=abc123" ...`: send a cookie.

## Concepts

- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`08-content-types-and-mime-types.md`](../../concepts/08-content-types-and-mime-types.md)
- [`12-cookies.md`](../../concepts/12-cookies.md)
- [`14-http-caching.md`](../../concepts/14-http-caching.md)
