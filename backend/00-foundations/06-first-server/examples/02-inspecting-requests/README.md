# Inspecting Requests

*`00-foundations/06-first-server/examples/02-inspecting-requests/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that logs every request: method, path, headers, and body. You can see exactly what the client sends.

## Concepts It Demonstrates

- [`04-requests-and-responses.md`](../../concepts/04-requests-and-responses.md)
- [`05-understanding-urls.md`](../../concepts/05-understanding-urls.md)
- [`08-http-headers.md`](../../concepts/08-http-headers.md)
- [`09-request-bodies.md`](../../concepts/09-request-bodies.md)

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
- Print all headers with `dict(self.headers)`.
- Read and print the body for POST requests.
