# Content Types and MIME Types

*`00-foundations/08-http-deep-dive/concepts/08-content-types-and-mime-types.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The body has a type. How does the receiver know what it is?

---

## What a MIME Type Is

A **MIME type** (Multipurpose Internet Mail Extensions type) identifies the format of data. In HTTP, the `Content-Type` header carries the MIME type. Common types:

| Type | Meaning |
|---|---|
| `application/json` | JSON data |
| `text/html` | HTML document |
| `text/plain` | Plain text |
| `image/png` | PNG image |
| `image/jpeg` | JPEG image |
| `application/xml` | XML data |

---

## Content-Type in Requests and Responses

In a request, `Content-Type` tells the server how to parse the body. In a response, `Content-Type` tells the client how to interpret the body.

---

## Why It Matters

Without `Content-Type: application/json`, a client may not parse the body as JSON. Without `Content-Type: text/html`, a browser may not render HTML correctly. The header is the contract between sender and receiver.

---

## Where This Shows Up

Your shop API returns JSON, so every response sets `Content-Type: application/json`. A client posting JSON sets the same header on the request. Your server reads it to decide whether to parse with `json.loads`.

---

## Try It

Run `curl -v http://localhost:8000/products`. Check that the response has `Content-Type: application/json`. Then request a plain-text endpoint and check `Content-Type: text/plain`.

---

## What You Need to Understand

- a MIME type identifies a data format
- `Content-Type` carries the MIME type in HTTP
- common types: `application/json`, `text/html`, `text/plain`, `image/png`, `image/jpeg`
- `Content-Type` in requests tells the server how to parse the body; in responses tells the client how to interpret it

---

## Exercise

For each of these, name the MIME type: a JSON API response, an HTML web page, a plain text file, a PNG image.

---

## Checkpoint

Explain, in your own words:

1. What is a MIME type?
2. What does `Content-Type` do in a request? In a response?
3. Why does `Content-Type` matter?
