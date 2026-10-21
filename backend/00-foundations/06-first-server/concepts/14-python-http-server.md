# Python HTTP Server

*`00-foundations/06-first-server/concepts/14-python-http-server.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Python's standard library has `http.server`. How do you use it to build a server?

---

## HTTPServer and BaseHTTPRequestHandler

`http.server.HTTPServer` is the server: it listens on a port and accepts connections. `http.server.BaseHTTPRequestHandler` is the handler: you subclass it and override `do_GET`, `do_POST`, etc. to handle each method.

---

## A Minimal Server

```python
from http.server import HTTPServer, BaseHTTPRequestHandler
import json

class ShopHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/products":
            body = json.dumps([{"id": 1, "name": "Rice bag", "price": 25.50}]).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()

server = HTTPServer(("localhost", 8000), ShopHandler)
server.serve_forever()
```

---

## Key Methods

- `self.path`: the request path.
- `self.command`: the HTTP method (GET, POST, etc.).
- `self.headers`: the request headers.
- `self.rfile`: read the request body from here.
- `self.wfile`: write the response body here.
- `self.send_response(code)`: send the status line.
- `self.send_header(name, value)`: send a header.
- `self.end_headers()`: finish headers (sends the blank line).
- `self.send_body(data)`: not built-in; use `self.wfile.write(data)`.

---

## Reading the Body

```python
length = int(self.headers.get("Content-Length", 0))
body = self.rfile.read(length)
data = json.loads(body)
```

---

## Running and Testing

Run `python server.py`. The server blocks on `serve_forever()`. Test with `curl` in another terminal. Press Ctrl+C to stop.

---

## Where This Shows Up

Your shop server is this: `HTTPServer` plus a handler subclass. You add routes for `/products` and `/products/<id>`, handle GET, POST, PUT, DELETE, return JSON, read bodies, and set status codes.

---

## Try It

Create the minimal server above. Run it. Test `GET /products` with `curl`. Test an unknown path and confirm 404.

---

## What You Need to Understand

- `HTTPServer` listens and accepts connections
- `BaseHTTPRequestHandler` is subclassed; override `do_GET`, `do_POST`, etc.
- `self.path`, `self.command`, `self.headers`, `self.rfile`, `self.wfile`
- `send_response`, `send_header`, `end_headers`, `wfile.write` build the response
- read the body with `rfile.read` using `Content-Length`

---

## Exercise

Extend the minimal server to handle `POST /products`: read the JSON body, add the product to a list, return it with status 201 and `Content-Type: application/json`.

---

## Checkpoint

Explain, in your own words:

1. What do `HTTPServer` and `BaseHTTPRequestHandler` do?
2. How do you read the request body?
3. How do you send a JSON response with the right status and headers?
