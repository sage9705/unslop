# Example: Headers and Content Types

*`00-foundations/08-http-deep-dive/examples/05-headers-and-content-types/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns different content types (`application/json`, `text/html`, `text/plain`) and sets appropriate `Content-Type` headers.

## Concepts It Demonstrates

- [`06-http-headers.md`](../../concepts/06-http-headers.md), headers
- [`08-content-types-and-mime-types.md`](../../concepts/08-content-types-and-mime-types.md), MIME types

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/json
curl -v http://localhost:8000/html
curl -v http://localhost:8000/text
```

## Sample Output

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 22

{"message": "hello"}
```

## Try Changing

- Add `Content-Length` to every response.
- Add `Content-Type: text/html` for an HTML endpoint.
- Use `Accept` header to choose the content type (content negotiation).
