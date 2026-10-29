# HTTP Headers

*`00-foundations/08-http-deep-dive/concepts/06-http-headers.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Headers are metadata attached to every HTTP message. What do they do?

---

## What Headers Are

Headers are `Name: Value` pairs sent with every HTTP message. They describe the message without being part of the body:

- `Content-Type: application/json`: the body is JSON
- `Content-Length: 42`: the body is 42 bytes
- `Host: localhost:8000`: which server the client is talking to
- `Accept: application/json`: the client wants JSON back
- `User-Agent: curl/8.0`: what program the client is
- `Cache-Control: max-age=3600`: how long the response may be cached
- `Set-Cookie: session=abc123`: the server asks the client to store a cookie
- `Location: /products/5`: the resource moved here

---

## Request Headers vs Response Headers

Request headers come from the client: what it wants, who it is, what it can accept. Response headers come from the server: what it sent, how big it is, how to cache it, where the resource moved.

---

## Content-Type

`Content-Type` is one of the most important headers. It tells the receiver how to interpret the body. `application/json` means parse as JSON. `text/html` means parse as HTML. `text/plain` means plain text. Without it, the receiver may not know how to read the body.

---

## Where This Shows Up

Your server must set `Content-Type: application/json` when returning JSON. A client sending JSON must set `Content-Type: application/json` on the request. Your server reads `Content-Type` on incoming requests to decide how to parse the body.

---

## Try It

Use `curl -v` and look at headers in both directions:

```bash
curl -v -H "Accept: application/json" http://localhost:8000/products
```

`-H` adds a request header. The response shows `Content-Type: application/json` if your server sets it correctly.

---

## What You Need to Understand

- headers are key-value metadata on every HTTP message
- request headers come from the client; response headers from the server
- `Content-Type` tells how to interpret the body
- header names are case-insensitive

---

## Exercise

List five headers you might see in an HTTP response. For each, say what it means. Then say which headers your server must set when returning JSON.

---

## Checkpoint

Explain, in your own words:

1. What are HTTP headers?
2. What is the difference between request headers and response headers?
3. Why does `Content-Type` matter?
