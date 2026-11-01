# Exercise: Identify HTTP Message Components

*`00-foundations/08-http-deep-dive/exercises/01-identify-http-message-components/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Look at a real HTTP exchange and identify every component: start line, headers, body, status code.

## What You Need to Build

1. Start your shop server on `localhost:8000`.
2. Run `curl -v http://localhost:8000/products`.
3. Identify and write down:
   - The request line (method, path, HTTP version)
   - All request headers
   - The request body (or none)
   - The status line (HTTP version, status code, reason)
   - All response headers
   - The response body
4. Run `curl -v http://localhost:8000/products/999` and identify the 404 response components.

## Concepts You'll Need

- [`02-http-message-structure.md`](../../concepts/02-http-message-structure.md)
- [`03-http-request-line.md`](../../concepts/03-http-request-line.md)
- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)
- [`06-http-headers.md`](../../concepts/06-http-headers.md)

## Self Check

```bash
curl -v http://localhost:8000/products
```

You should see status 200 and a JSON body.

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/products/999
```

You should see status 404 with an error body.
