# Requests and Responses

*`00-foundations/06-first-server/concepts/04-requests-and-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What does an HTTP request actually look like? What does a response look like?

---

## An HTTP Request

A request has four parts:

1. **Method:** GET, POST, PUT, PATCH, DELETE.
2. **Path:** `/products`, `/orders/5`.
3. **Headers:** metadata like `Host`, `Content-Type`, `User-Agent`.
4. **Body:** data sent with the request (used with POST, PUT, PATCH).

Example request:

```
GET /products/1 HTTP/1.1
Host: localhost:8000
Accept: application/json
```

---

## An HTTP Response

A response has four parts:

1. **Status line:** HTTP version, status code, reason phrase (`HTTP/1.1 200 OK`).
2. **Headers:** metadata like `Content-Type`, `Content-Length`, `Server`.
3. **Body:** the actual content (HTML, JSON, text).
4. A blank line separates headers from body.

Example response:

```
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 42

{"id": 1, "name": "Rice bag", "price": 25.50}
```

---

## Where This Shows Up

Your server reads incoming requests and writes outgoing responses. It parses the method and path to decide what to do. It sets the status code and headers to tell the client what happened. It writes the body with the data the client asked for.

---

## Try It

Use `curl -v` to request a page. Identify the request method, path, headers. Identify the response status line, headers, and body. The blank line between them is real: it is where headers end and body begins.

---

## What You Need to Understand

- a request has method, path, headers, body
- a response has status line, headers, body
- headers are metadata about the message
- the body carries the actual data

---

## Exercise

Write out an HTTP request for `GET /orders/3?format=json`. Include a Host header and an Accept header. Then write the response: status 200, Content-Type header, and a JSON body with one order.

---

## Checkpoint

Explain, in your own words:

1. What four parts does an HTTP request have?
2. What four parts does an HTTP response have?
3. What separates headers from body in both?
