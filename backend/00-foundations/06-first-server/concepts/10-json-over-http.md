# JSON Over HTTP

*`00-foundations/06-first-server/concepts/10-json-over-http.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

JSON is the most common format for APIs. How does it travel over HTTP?

---

## JSON Is the Body

JSON over HTTP means the request or response body contains JSON. The `Content-Type` header is `application/json`. The client or server parses the JSON text into data structures.

Example response:

```
HTTP/1.1 200 OK
Content-Type: application/json

{"id": 1, "name": "Rice bag", "price": 25.50, "stock": 40}
```

---

## Why JSON

JSON is:
- Text-based: easy to read and debug.
- Language-independent: every language can parse it.
- Simple: objects, arrays, strings, numbers, booleans, null.
- Universal for APIs: almost every web API uses JSON.

---

## Sending JSON

The client sends JSON in the body with `Content-Type: application/json`. The server reads the body, parses it, and uses the data. The server sends JSON back the same way.

---

## Parsing and Errors

If the body is not valid JSON, the server returns 400 Bad Request. The server should never crash on bad JSON. It catches the parse error and tells the client what went wrong.

---

## Where This Shows Up

Your shop API returns products as JSON. Clients create orders by sending JSON. JSON is the shared format between your server and the world.

---

## Try It

Use `curl` to send and receive JSON:

```bash
curl -s http://localhost:8000/products | python3 -m json.tool
```

`-s` silences progress. `python3 -m json.tool` pretty-prints the JSON response.

---

## What You Need to Understand

- JSON over HTTP means the body is JSON with `Content-Type: application/json`
- JSON is text-based, language-independent, and universal for APIs
- the server parses incoming JSON and writes outgoing JSON
- invalid JSON gets 400 Bad Request, never a crash

---

## Exercise

Write a JSON response for `GET /products/1`: id, name, price, stock. Then write the JSON request body to create that same product with `POST /products`.

---

## Checkpoint

Explain, in your own words:

1. What does JSON over HTTP mean?
2. Why is JSON used for APIs?
3. What happens if the body is not valid JSON?
