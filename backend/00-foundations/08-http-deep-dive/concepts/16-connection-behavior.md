# Connection Behavior

*`00-foundations/08-http-deep-dive/concepts/16-connection-behavior.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Does each HTTP request need a new TCP connection? How do connections behave?

---

## HTTP/1.1 Connections

In HTTP/1.1, connections are **persistent** by default. After one request-response exchange, the connection stays open for more requests. The `Connection: keep-alive` header signals this. This avoids the cost of a new TCP handshake for every request.

---

## Closing Connections

`Connection: close` tells the other side to close the connection after this response. Either the client or server can send it.

---

## Pipelining (HTTP/1.1)

HTTP/1.1 pipelining lets a client send multiple requests without waiting for responses. It is rarely used because of head-of-line blocking (a slow request blocks later ones).

---

## HTTP/2 Connections

HTTP/2 uses a single connection for multiple concurrent requests and responses. It multiplexes streams over one TCP connection, avoiding head-of-line blocking. HTTP/2 is binary, not text.

---

## Where This Shows Up

Your browser opens a few connections to a server and reuses them for many requests (images, scripts, API calls). Your `curl` command opens one connection, sends one request, and closes it unless you use `--keepalive`.

---

## Try It

Run `curl -v http://localhost:8000/products`. Check the `Connection` header. Run `curl --keepalive -v http://localhost:8000/products` twice and see if the connection is reused.

---

## What You Need to Understand

- HTTP/1.1 connections are persistent by default (`keep-alive`)
- `Connection: close` closes after the response
- HTTP/2 multiplexes many requests over one connection
- persistent connections avoid repeated TCP handshakes

---

## Exercise

Explain why a browser reuses connections instead of opening a new one for every image on a page.

---

## Checkpoint

Explain, in your own words:

1. What does persistent connection mean?
2. What does `Connection: close` do?
3. How does HTTP/2 differ from HTTP/1.1 in connection behavior?
