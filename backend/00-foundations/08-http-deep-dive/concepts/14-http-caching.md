# HTTP Caching

*`00-foundations/08-http-deep-dive/concepts/14-http-caching.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Fetching data over the network is slow. How do clients avoid re-fetching unchanged data?

---

## What HTTP Caching Is

**HTTP caching** lets clients and intermediaries store responses and reuse them instead of re-fetching. It saves time, bandwidth, and server load.

---

## Cache-Control

`Cache-Control` is the main header for caching:

- `Cache-Control: max-age=3600`: the response is fresh for 3600 seconds.
- `Cache-Control: no-cache`: the response must be validated with the server before reuse.
- `Cache-Control: no-store`: the response must not be stored at all.
- `Cache-Control: public`: any cache may store the response.
- `Cache-Control: private`: only the browser may store the response.

---

## ETag and Validation

An **ETag** is a version identifier for a resource. The server sends `ETag: "abc123"` in the response. On later requests, the client sends `If-None-Match: "abc123"`. If the resource has not changed, the server returns `304 Not Modified` with no body. The client uses its cached copy.

---

## Where This Shows Up

Your shop API's `GET /products` returns `Cache-Control: max-age=60` and `ETag: "v1"`. The client caches the product list for 60 seconds. After that, it sends `If-None-Match` and gets `304` if nothing changed.

---

## Try It

Use `curl -v` twice:

```bash
curl -v http://localhost:8000/products
curl -v -H "If-None-Match: \"v1\"" http://localhost:8000/products
```

The second should return `304 Not Modified` if the ETag matches.

---

## What You Need to Understand

- HTTP caching stores responses for reuse
- `Cache-Control` controls freshness: `max-age`, `no-cache`, `no-store`, `public`, `private`
- `ETag` identifies a resource version; `If-None-Match` validates it
- `304 Not Modified` means use the cached copy

---

## Exercise

Write the response headers for `GET /products` that allow caching for 5 minutes and include an ETag of `"v2"`. Then write the request header the client sends to validate the cache.

---

## Checkpoint

Explain, in your own words:

1. What is HTTP caching?
2. What does `Cache-Control: max-age=3600` mean?
3. How does `ETag`/`If-None-Match` work?
4. What does `304 Not Modified` mean?
