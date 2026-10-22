# Exercise: Handle Different Paths

*`00-foundations/06-first-server/exercises/03-handle-different-paths/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a server with multiple paths: `/catalog`, `/health`, and `/`.

## What You Need to Build

1. `GET /` returns "Welcome to the shop API" as plain text.
2. `GET /catalog` returns a JSON list of three products with `Content-Type: application/json`.
3. `GET /health` returns `{"status": "ok"}` as JSON.
4. Any other path returns 404 with a JSON body `{"error": "not found"}`.

## Concepts You'll Need

- [`12-routing.md`](../../concepts/12-routing.md)
- [`10-json-over-http.md`](../../concepts/10-json-over-http.md)
- [`07-http-status-codes.md`](../../concepts/07-http-status-codes.md)

## Self Check

```bash
curl http://localhost:8000/
curl http://localhost:8000/catalog
curl http://localhost:8000/health
curl http://localhost:8000/unknown
```

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/catalog
```

Status 200, `Content-Type: application/json`, body is a JSON array of three products.
