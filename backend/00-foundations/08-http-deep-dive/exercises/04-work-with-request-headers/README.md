# Exercise: Work with Request Headers

*`00-foundations/08-http-deep-dive/exercises/04-work-with-request-headers/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Read and act on request headers: `Accept`, `Content-Type`, `Cookie`.

## What You Need to Build

Build a server that:

1. Reads `Accept` and returns JSON or HTML accordingly (content negotiation).
2. Reads `Content-Type` on POST and rejects non-JSON bodies with 400.
3. Reads `Cookie` and returns personalized data if a session cookie is present.

## Concepts You'll Need

- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`08-content-types-and-mime-types.md`](../../concepts/08-content-types-and-mime-types.md)
- [`12-cookies.md`](../../concepts/12-cookies.md)
- [`15-content-negotiation.md`](../../concepts/15-content-negotiation.md)

## Self Check

```bash
curl -v -H "Accept: application/json" http://localhost:8000/products
```

Returns JSON with `Content-Type: application/json`.

## Verify

Run from inside the folder:

```bash
curl -v -H "Accept: text/html" http://localhost:8000/products
```

Returns HTML with `Content-Type: text/html`.
