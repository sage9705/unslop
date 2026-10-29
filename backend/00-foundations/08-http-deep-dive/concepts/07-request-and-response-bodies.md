# Request and Response Bodies

*`00-foundations/08-http-deep-dive/concepts/07-request-and-response-bodies.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

GET requests have no body. What does a body do, and when is it used?

---

## What a Request Body Is

The body is data sent after the headers and a blank line. GET requests typically have no body. POST, PUT, and PATCH requests usually have a body: the data to create or update a resource.

Example POST:

```
POST /products HTTP/1.1
Host: localhost:8000
Content-Type: application/json
Content-Length: 38

{"name": "Tea", "price": 4.00, "stock": 50}
```

---

## Content-Length

`Content-Length` tells the receiver how many bytes the body has. The server reads exactly that many bytes after the headers. Without it, the server does not know where the body ends.

---

## Transfer-Encoding

An alternative to `Content-Length` is `Transfer-Encoding: chunked`, where the body is sent in chunks. The receiver reads until a zero-length chunk. HTTP/1.1 supports both.

---

## Reading the Body

Your server reads `Content-Length` bytes from the input stream, then parses the body (usually as JSON). If the body is malformed, the server returns 400 Bad Request.

---

## Response Bodies

Responses usually have a body: HTML, JSON, text, an image. `204 No Content` responses have no body. `304 Not Modified` responses have no body.

---

## Where This Shows Up

When a client creates a product with `POST /products`, it sends product data in the body. Your server reads the body, parses JSON, validates, inserts, and responds. The body is how data travels from client to server.

---

## Try It

Use `curl` to send a body:

```bash
curl -X POST http://localhost:8000/products \
  -H "Content-Type: application/json" \
  -d '{"name": "Tea", "price": 4.00}'
```

`-d` sends the body. Your server reads it and responds.

---

## What You Need to Understand

- the body carries data after the headers and blank line
- GET usually has no body; POST, PUT, PATCH usually do
- `Content-Length` says how many bytes the body has; `Transfer-Encoding: chunked` is an alternative
- the server reads the body, then parses it

---

## Exercise

Write out a complete POST request to create an order: method, path, `Content-Type`, `Content-Length`, blank line, and a JSON body with `customer_id` and `total`.

---

## Checkpoint

Explain, in your own words:

1. What is an HTTP request body?
2. Which methods usually have a body? Which do not?
3. What does `Content-Length` do?
