# Content Negotiation

*`00-foundations/08-http-deep-dive/concepts/15-content-negotiation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A resource can exist in multiple formats. How do client and server agree on which one to use?

---

## What Content Negotiation Is

**Content negotiation** is the process of choosing the representation of a resource. The client tells the server what it wants; the server picks the best match and tells the client what it sent (via `Content-Type`).

---

## Client-Driven Negotiation

The client sends `Accept` headers:

- `Accept: application/json`: the client wants JSON.
- `Accept: text/html`: the client wants HTML.
- `Accept: application/json, text/html`: the client accepts either, prefers JSON.

The server picks one and sets `Content-Type` in the response to say what it sent.

---

## Server-Driven Negotiation

Less common: the server provides multiple URLs or a format list, and the client picks. Most web APIs use client-driven negotiation via `Accept`.

---

## Where This Shows Up

Your shop API:
- Client sends `Accept: application/json` → server returns JSON with `Content-Type: application/json`.
- Client sends `Accept: text/html` → server returns HTML with `Content-Type: text/html`.
- Client sends `Accept: */*` → server sends whatever it has, usually JSON.

---

## Try It

Use `curl` with different `Accept` headers:

```bash
curl -v -H "Accept: application/json" http://localhost:8000/products/1
curl -v -H "Accept: text/html" http://localhost:8000/products/1
```

Check the `Content-Type` in each response.

---

## What You Need to Understand

- content negotiation chooses the representation of a resource
- the client sends `Accept`; the server responds with `Content-Type`
- `Accept: application/json` means the client wants JSON
- `*/*` means the client accepts anything

---

## Exercise

Write the request header for a client that wants JSON. Write the response header the server sends to confirm it sent JSON. Then do the same for HTML.

---

## Checkpoint

Explain, in your own words:

1. What is content negotiation?
2. What does the `Accept` header do?
3. What does the `Content-Type` response header do?
