# Debugging: Invalid Request Body

*`00-foundations/06-first-server/debugging/04-invalid-request-body/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I POST JSON to `/products` and get 500 Internal Server Error. Or my server crashes on bad input."

## Reproduce It

```bash
curl -X POST http://localhost:8000/products -d 'not json'
```

## Investigate

1. Are you reading the body using `Content-Length`? Without it, you may read too much or too little.
2. Are you calling `json.loads` on the body? Invalid JSON raises an exception.
3. Is that exception caught? If not, the handler crashes and the server returns 500 (or the connection dies).

## Fix It

1. Read `Content-Length` from headers and read exactly that many bytes from `self.rfile`.
2. Wrap `json.loads` in a try/except.
3. On parse failure, send 400 Bad Request with an error message.

<details>
<summary>Hint, if you're genuinely stuck</summary>

```python
length = int(self.headers.get("Content-Length", 0))
body = self.rfile.read(length)
try:
    data = json.loads(body)
except json.JSONDecodeError:
    self.send_response(400)
    self.send_header("Content-Type", "application/json")
    self.end_headers()
    self.wfile.write(b'{"error": "invalid json"}')
    return
```

</details>

## Self Check

```bash
curl -X POST http://localhost:8000/products -d 'not json'
```

Should return 400 with an error message, not 500 or a crash.
