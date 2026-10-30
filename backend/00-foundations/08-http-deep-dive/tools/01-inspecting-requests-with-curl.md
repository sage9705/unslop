# Tool: Inspecting Requests with curl

*`00-foundations/08-http-deep-dive/tools/01-inspecting-requests-with-curl.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows exactly what an HTTP client sends: the request line, headers, and body, using `curl -v`.

## The Command

```bash
curl -v <url>
```

Examples:
```bash
curl -v http://localhost:8000/products
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}'
curl -v -H "Accept: application/json" http://localhost:8000/products/1
```

## What to Look For

Lines starting with `>` are the request:
- The first `>` line is the request line (`GET /products HTTP/1.1`).
- The rest are request headers (`Host`, `Accept`, `User-Agent`, `Content-Type`).
- A blank line separates headers from body.
- If you used `-d`, the body appears after the blank line.

## Sample Output

```
*   Trying 127.0.0.1:8000...
* Connected to localhost (127.0.0.1) port 8000
> GET /products HTTP/1.1
> Host: localhost:8000
> User-Agent: curl/8.0
> Accept: */*
>
* Connection #0 to host localhost left intact
< HTTP/1.1 200 OK
< Content-Type: application/json
```

## Try It

1. `curl -v http://localhost:8000/products`: see a GET request.
2. `curl -v -X POST ... -d '...'`: see a POST request with a body.
3. `curl -v -H "Accept: application/json" ...`: see a custom request header.

## Concepts

- [`03-http-request-line.md`](../../concepts/03-http-request-line.md)
- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`07-request-and-response-bodies.md`](../../concepts/07-request-and-response-bodies.md)
