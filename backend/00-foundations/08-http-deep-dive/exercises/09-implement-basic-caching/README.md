# Exercise: Implement Basic Caching

*`00-foundations/08-http-deep-dive/exercises/09-implement-basic-caching/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Add `Cache-Control` and `ETag` headers to GET responses, and return `304 Not Modified` when appropriate.

## What You Need to Build

Build a server that:

1. `GET /products` returns products with `Cache-Control: max-age=60` and `ETag: "v1"`.
2. When the client sends `If-None-Match: "v1"` and nothing changed, returns `304 Not Modified` with no body.
3. When the ETag doesn't match, returns 200 with the full body.

## Concepts You'll Need

- [`14-http-caching.md`](../../concepts/14-http-caching.md)

## Self Check

```bash
curl -v http://localhost:8000/products
```

Returns 200 with `Cache-Control` and `ETag`.

## Verify

Run from inside the folder:

```bash
curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/products
```

Returns 304 Not Modified with no body.
