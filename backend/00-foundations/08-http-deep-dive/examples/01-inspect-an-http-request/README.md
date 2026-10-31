# Example: Inspect an HTTP Request

*`00-foundations/08-http-deep-dive/examples/01-inspect-an-http-request/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that logs every incoming request: method, path, headers, and body. You can see exactly what the client sends.

## Concepts It Demonstrates

- [`02-http-message-structure.md`](../../concepts/02-http-message-structure.md), message structure
- [`03-http-request-line.md`](../../concepts/03-http-request-line.md), request line
- [`06-http-headers.md`](../../concepts/06-http-headers.md), headers
- [`07-request-and-response-bodies.md`](../../concepts/07-request-and-response-bodies.md), bodies

## How to Run

```bash
python server.py
```

Then in another terminal:

```bash
curl -v -H "X-Custom: hello" http://localhost:8000/products
```

## Sample Output (server log)

```
GET /products
Host: localhost:8000
X-Custom: hello
Accept: */*
```

## Try Changing

- Log `self.command` and `self.path` on every request.
- Print all headers.
- Read and print the body for POST requests.
