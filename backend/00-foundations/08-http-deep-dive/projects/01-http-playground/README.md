# Project: HTTP Playground

*`00-foundations/08-http-deep-dive/projects/01-http-playground/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build an HTTP playground: a single server that demonstrates every HTTP behavior you have learned. It is a sandbox for experimenting with methods, status codes, headers, bodies, content types, cookies, redirects, caching, and content negotiation.

## What You Need to Build

1. `GET /`: return HTML with `Content-Type: text/html`.
2. `GET /api/products`: return JSON with `Content-Type: application/json`, `Cache-Control`, and `ETag`.
3. `POST /api/products`: create a product from JSON body (201 with `Location`, or 400).
4. `GET /api/products/<id>`: read one product (200 or 404).
5. `PUT /api/products/<id>`: replace a product (200 or 404).
6. `DELETE /api/products/<id>`: remove a product (204 or 404).
7. `GET /redirect`: return 301 with `Location: /`.
8. `GET /login`: set a session cookie (`Set-Cookie`).
9. `GET /profile`: read the cookie and return a profile (200 or 401).
10. Content negotiation via `Accept` header on `/api/products/<id>` (JSON or HTML).

## Concepts You'll Need

All concepts from `01-revisiting-http.md` through `17-the-complete-http-lifecycle.md`.

## How to Run

```bash
python server.py
```

Then test with `curl` in another terminal.

## Verify

- `curl -v http://localhost:8000/` returns HTML (200).
- `curl -v http://localhost:8000/api/products` returns JSON with `Cache-Control` and `ETag` (200).
- `curl -v -X POST http://localhost:8000/api/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"` returns 201 with `Location`.
- `curl -v http://localhost:8000/redirect` returns 301 with `Location`.
- `curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/api/products` returns 304.
