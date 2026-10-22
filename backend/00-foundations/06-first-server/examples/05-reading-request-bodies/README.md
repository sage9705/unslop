# Reading Request Bodies

*`00-foundations/06-first-server/examples/05-reading-request-bodies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that reads JSON request bodies from POST and PUT requests, parses them, and echoes them back.

## Concepts It Demonstrates

- [`09-request-bodies.md`](../../concepts/09-request-bodies.md)
- [`10-json-over-http.md`](../../concepts/10-json-over-http.md)
- [`14-python-http-server.md`](../../concepts/14-python-http-server.md)

## How to Run

```bash
python server.py
```

Then:

```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Tea", "price": 4.00}'
```

## Sample Output

```
Received: {"name": "Tea", "price": 4.00}
```

## Try Changing

- Read `Content-Length` and use `self.rfile.read(length)`.
- Parse the body with `json.loads`.
- Return 400 if the body is not valid JSON.
