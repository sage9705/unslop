# Debugging: Malformed HTTP Response

*`00-foundations/08-http-deep-dive/debugging/05-malformed-http-response/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"The client got a response but could not parse it. The headers and body are mixed up."

## Reproduce It

```bash
curl -v http://localhost:8000/products
```

The output looks garbled: headers in the body, or body where headers should be.

## Investigate

1. Did you call `end_headers()` before writing the body? Without it, there is no blank line separating headers from body.
2. Did you write headers and body in the wrong order?
3. Did you write extra data after the body?

## Fix It

1. Follow the order: `send_response(code)`, `send_header(name, value)` (repeated), `end_headers()`, then `wfile.write(body)`.
2. `end_headers()` sends the blank line. Everything after is the body.
3. Do not write anything after the body.

<details>
<summary>Hint, if you're genuinely stuck</summary>

```python
self.send_response(200)
self.send_header("Content-Type", "application/json")
self.send_header("Content-Length", str(len(body)))
self.end_headers()
self.wfile.write(body)
```

`end_headers()` is the divider between headers and body.

</details>

## Self Check

```bash
curl -v http://localhost:8000/products
```

The response should have clean headers, a blank line, then a clean body.
