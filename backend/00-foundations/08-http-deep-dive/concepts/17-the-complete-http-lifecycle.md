# The Complete HTTP Lifecycle

*`00-foundations/08-http-deep-dive/concepts/17-the-complete-http-lifecycle.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You type a URL. What happens, step by step, from the first byte to the last?

---

## The Complete Lifecycle

1. **DNS:** The client resolves the domain name to an IP address.
2. **TCP:** The client opens a TCP connection to the server (three-way handshake).
3. **TLS (if HTTPS):** The client and server negotiate encryption.
4. **HTTP Request:** The client sends the request line, headers, and optional body.
5. **Server Reads:** The server reads the request: method, path, headers, body.
6. **Route:** The server matches method + path to a handler.
7. **Handle:** The handler runs, reads or writes data, decides the status code.
8. **HTTP Response:** The server sends the status line, headers, and body.
9. **Client Receives:** The client reads the response and processes the body.
10. **Close or Reuse:** The connection closes or stays open for more requests.

---

## Where It Can Fail

| Layer | Failure | Symptom |
|---|---|---|
| DNS | Name not found | "server not found" |
| TCP | Server not listening | "connection refused" |
| TCP | Network unreachable | "connection timed out" |
| TLS | Certificate invalid | "secure connection failed" |
| HTTP | Bad request | `400 Bad Request` |
| HTTP | Resource missing | `404 Not Found` |
| HTTP | Server error | `500 Internal Server Error` |

---

## Where This Shows Up

Every `curl http://localhost:8000/products` goes through this entire chain. If the API is slow or failing, the problem could be at any layer. You use `nslookup`, `ping`, `netstat`, and `curl -v` to find which layer is at fault.

---

## Try It

Run `curl -v https://example.com/`. Watch each step: DNS lookup, TCP connection, TLS handshake, HTTP request, HTTP response. Each line is one step in the chain.

---

## What You Need to Understand

- the lifecycle: DNS, TCP, TLS (if HTTPS), HTTP request, server handling, HTTP response, client receives, close or reuse
- each layer adds its concern: names, connections, encryption, data
- failures can happen at any layer
- `curl -v` shows each step

---

## Exercise

Trace `curl http://localhost:8000/products`. List each step: DNS (skipped for localhost), TCP handshake, HTTP request, server handling, HTTP response.

---

## Checkpoint

Explain, in your own words:

1. What are the steps of a complete HTTP request?
2. Where can the request fail?
3. How do you find which layer is at fault?
