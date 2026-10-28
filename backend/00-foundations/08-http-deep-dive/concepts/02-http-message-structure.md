# HTTP Message Structure

*`00-foundations/08-http-deep-dive/concepts/02-http-message-structure.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What does an HTTP message actually look like? What are its parts?

---

## An HTTP Message Has Three Parts

Every HTTP message (request or response) has:

1. **Start line**: for a request, the request line; for a response, the status line.
2. **Headers**: zero or more header fields, each `Name: Value`.
3. **Body**: optional data after a blank line.

The blank line between headers and body is required. It marks where headers end and the body begins.

---

## HTTP Request Example

```
GET /products/1 HTTP/1.1
Host: localhost:8000
Accept: application/json
```

No body. The blank line after headers is implied.

---

## HTTP Response Example

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 42

{"id": 1, "name": "Rice bag", "price": 25.50}
```

Status line, two headers, blank line, JSON body.

---

## Headers Are Key-Value Pairs

Each header is `Name: Value`. Header names are case-insensitive: `Content-Type` and `content-type` are the same. Multiple headers with the same name can appear (e.g. multiple `Set-Cookie`).

---

## Where This Shows Up

Your server builds responses: it writes the status line, adds headers, writes the blank line, writes the body. Your client builds requests: it writes the request line, adds headers, optionally writes the body.

---

## Try It

Run `curl -v http://localhost:8000/products`. Identify:
- The request start line (`> GET ...`).
- The request headers (`> Host: ...`, `> Accept: ...`).
- The response start line (`< HTTP/1.1 ...`).
- The response headers (`< Content-Type: ...`).
- The blank line.
- The response body.

---

## What You Need to Understand

- an HTTP message has a start line, headers, and an optional body
- the request line is the start line of a request; the status line is the start line of a response
- headers are `Name: Value` pairs, case-insensitive
- a blank line separates headers from body

---

## Exercise

Write out a complete HTTP request for `GET /products?category=grains HTTP/1.1` with `Host` and `Accept` headers. Then write the response: status line, `Content-Type`, `Content-Length`, blank line, and a JSON body with two products.

---

## Checkpoint

Explain, in your own words:

1. What are the three parts of an HTTP message?
2. What is the difference between the request line and the status line?
3. What separates headers from body?
