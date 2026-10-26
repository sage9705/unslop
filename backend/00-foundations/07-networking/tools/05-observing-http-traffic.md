# Tool: Observing HTTP Traffic

*`00-foundations/07-networking/tools/05-observing-http-traffic.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows the full HTTP conversation: request headers, response headers, status code, and body, using `curl -v`.

## The Command

```bash
curl -v <url>
```

Examples:
```bash
curl -v http://localhost:8000/products
curl -v https://example.com/
```

## What to Look For

- Lines starting with `>` are the request your client sent.
- Lines starting with `<` are the response the server sent.
- The status line: `HTTP/1.1 200 OK`.
- Headers: `Content-Type`, `Content-Length`, `Server`.
- A blank line separates headers from body.

## Sample Output

```
*   Trying 127.0.0.1:8000...
* Connected to localhost (127.0.0.1) port 8000
> GET /products HTTP/1.1
> Host: localhost:8000
> User-Agent: curl/8.0
> Accept: */*
>
< HTTP/1.1 200 OK
< Content-Type: application/json
< Content-Length: 52
<
[{"id":1,"name":"Rice bag","price":25.50,"stock":40}]
* Connection #0 to host localhost left intact
```

## Try It

1. Start your server on `localhost:8000`.
2. `curl -v http://localhost:8000/products`: see the request and response.
3. `curl -v http://localhost:8000/nonexistent`: see a 404 response.

## Concepts

- [`04-requests-and-responses.md`](../../../06-first-server/concepts/04-requests-and-responses.md)
- [`07-http-status-codes.md`](../../../06-first-server/concepts/07-http-status-codes.md)
- [`08-http-headers.md`](../../../06-first-server/concepts/08-http-headers.md)
