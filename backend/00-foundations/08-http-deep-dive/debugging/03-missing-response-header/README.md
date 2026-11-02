# Debugging: Missing Response Header

*`00-foundations/08-http-deep-dive/debugging/03-missing-response-header/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I returned JSON but the client did not parse it. Or the browser did not cache the response."

## Reproduce It

```bash
curl -v http://localhost:8000/products
```

Check for `Content-Type: application/json` or `Cache-Control`. They are missing.

## Investigate

1. Did you set `Content-Type` on the response? Without it, the client does not know how to read the body.
2. Did you set `Cache-Control`? Without it, the client does not know whether to cache.
3. Did you call `end_headers()` before writing the body? Headers must be sent first.

## Fix It

1. Add `self.send_header("Content-Type", "application/json")` before `end_headers()`.
2. Add `self.send_header("Cache-Control", "max-age=60")` for cacheable responses.
3. Confirm the order: `send_response`, `send_header` (repeated), `end_headers`, `wfile.write`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Headers must be sent before the body. `end_headers()` sends the blank line. Anything written after that is the body.

</details>

## Self Check

```bash
curl -v http://localhost:8000/products
```

`Content-Type: application/json` and `Cache-Control` should both appear.
