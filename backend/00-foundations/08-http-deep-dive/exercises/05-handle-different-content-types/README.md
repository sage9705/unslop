# Exercise: Handle Different Content Types

*`00-foundations/08-http-deep-dive/exercises/05-handle-different-content-types/`, part of [Unslop](https://github.com/sge9705/unslop)*

## The Problem

Handle requests and responses with different content types: JSON, HTML, plain text.

## What You Need to Build

Build a server that:

1. Returns JSON for `/api/products` with `Content-Type: application/json`.
2. Returns HTML for `/products` with `Content-Type: text/html`.
3. Returns plain text for `/health` with `Content-Type: text/plain`.
4. Reads `Content-Type` on POST and parses the body accordingly.

## Concepts You'll Need

- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`08-content-types-and-mime-types.md`](../../concepts/08-content-types-and-mime-types.md)
- [`07-request-and-response-bodies.md`](../../concepts/07-request-and-response-bodies.md)

## Self Check

```bash
curl -v http://localhost:8000/api/products
```

Returns JSON with `Content-Type: application/json`.

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/health
```

Returns plain text with `Content-Type: text/plain`.
