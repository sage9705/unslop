# Debugging: Unexpected Server Response

*`00-foundations/06-first-server/debugging/06-unexpected-server-response/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"The server responds, but the body is wrong: HTML instead of JSON, or empty, or the wrong data."

## Reproduce It

```bash
curl -v http://localhost:8000/products
```

Check the body and `Content-Type` header.

## Investigate

1. Is `Content-Type: application/json` set? Without it, the client may not parse as JSON.
2. Is the body actually JSON? A missing `wfile.write` means an empty body.
3. Is the right handler running? Log the path to confirm.
4. Are headers sent before the body? `end_headers()` must be called before `wfile.write`.

## Fix It

1. Set `Content-Type: application/json` on JSON responses.
2. Call `wfile.write` with the JSON-encoded body.
3. Call `end_headers()` before writing the body.
4. Confirm the handler matches the path you requested.

<details>
<summary>Hint, if you're genuinely stuck</summary>

```python
self.send_response(200)
self.send_header("Content-Type", "application/json")
self.send_header("Content-Length", str(len(body)))
self.end_headers()
self.wfile.write(body)
```

`end_headers()` sends the blank line; `wfile.write` sends the body after it.

</details>

## Self Check

```bash
curl -v http://localhost:8000/products
```

`Content-Type` should be `application/json` and the body should be valid JSON.
