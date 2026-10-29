# HTTP Request Line

*`00-foundations/08-http-deep-dive/concepts/03-http-request-line.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The request line is the first line of an HTTP request. What does it contain?

---

## The Request Line Has Three Parts

```
METHOD PATH HTTP/VERSION
```

1. **Method**: what the client wants to do: `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, etc.
2. **Path**: the resource on the server: `/products`, `/products/5`, `/orders?status=open`.
3. **HTTP version**: the version of HTTP: `HTTP/1.1` or `HTTP/2`.

Example:

```
GET /products/5 HTTP/1.1
```

---

## The Method Tells the Server the Intent

`GET` means read. `POST` means create. `PUT` means replace. `PATCH` means partial update. `DELETE` means remove. The method is part of the request line, not a header.

---

## The Path Identifies the Resource

The path tells the server which resource. It may include a query string after `?`: `/products?category=grains`. The path and query together are the request target.

---

## The HTTP Version Tells the Protocol

`HTTP/1.1` is the most common. `HTTP/2` is newer and multiplexes multiple requests over one connection. Your server and client must agree on a version they both support.

---

## Where This Shows Up

Your server's `do_GET` method receives the path. It uses the method (GET) and path (`/products` or `/products/5`) to route to the right handler. The HTTP version is handled by the server library.

---

## Try It

Run `curl -v http://localhost:8000/products/5`. Look at the `>` lines. The first line is the request line: `GET /products/5 HTTP/1.1`.

---

## What You Need to Understand

- the request line has three parts: method, path, HTTP version
- the method tells the server the intent (read, create, replace, update, remove)
- the path identifies the resource, optionally with a query string
- the HTTP version identifies the protocol version

---

## Exercise

Write out the request lines for: `GET /products`, `POST /products`, `PUT /products/5`, `DELETE /products/5`, `GET /products?category=grains&max_price=20`. For each, name the method, path, and any query string.

---

## Checkpoint

Explain, in your own words:

1. What three parts does the request line have?
2. What does the method tell the server?
3. What is the difference between path and query string?
