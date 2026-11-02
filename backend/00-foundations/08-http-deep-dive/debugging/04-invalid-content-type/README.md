# Debugging: Invalid Content Type

*`00-foundations/08-http-deep-dive/debugging/04-invalid-content-type/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I sent JSON but the server did not parse it. Or the server returned JSON but said `text/html`."

## Reproduce It

```bash
curl -X POST http://localhost:8000/products -d '{"name":"Tea"}'
```

No `Content-Type` header, or wrong one. The server does not parse the body as JSON.

## Investigate

1. Did the client send `Content-Type: application/json`? Without it, the server does not know the body is JSON.
2. Did the server read `Content-Type` and parse accordingly?
3. Did the server return `Content-Type: application/json` on JSON responses?

## Fix It

1. Client: add `-H "Content-Type: application/json"` when sending JSON.
2. Server: read `self.headers.get("Content-Type")` and parse the body as JSON only if it matches.
3. Server: set `Content-Type: application/json` on all JSON responses.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Without `Content-Type: application/json`, the server should not assume the body is JSON. It should return 400 or attempt to parse and fail gracefully.

</details>

## Self Check

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Returns 201. Without the header, returns 400.
