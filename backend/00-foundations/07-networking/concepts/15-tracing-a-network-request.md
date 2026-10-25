# Tracing a Network Request

*`00-foundations/07-networking/concepts/15-tracing-a-network-request.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You type a URL. What happens between your browser and the server, layer by layer?

---

## The Full Path

When you visit `https://shop.example.com/products`:

1. **DNS:** your computer looks up `shop.example.com` and gets `203.0.113.5`.
2. **TCP:** your computer opens a TCP connection to `203.0.113.5:443` (three-way handshake).
3. **TLS:** your computer and the server negotiate encryption (because HTTPS).
4. **HTTP:** your browser sends `GET /products` over the encrypted connection.
5. **Server:** the shop server reads the request, queries the database, builds a response.
6. **Response:** the server sends back `200 OK` with the product list as JSON.
7. **Close:** the connection closes or stays open for more requests.

---

## Each Layer Adds Its Part

| Layer | What Happens |
|---|---|
| Application | HTTP request and response |
| Transport | TCP connection, reliable ordered bytes |
| Internet | IP packets routed hop by hop |
| Link | Ethernet frames on the wire |

---

## Where It Can Fail

- **DNS fails:** you cannot look up the name. Error: "server not found."
- **TCP fails:** the server is not listening or unreachable. Error: "connection refused" or "timeout."
- **TLS fails:** the certificate is invalid. Error: "secure connection failed."
- **HTTP fails:** the server returns 404 or 500.
- **Server fails:** the server crashes or the database is down.

---

## Where This Shows Up

Every time you use your shop API, this entire chain happens. If the API is slow or failing, the problem could be at any layer. You use `ping`, `netstat`, `nslookup`, and `curl` to find which layer is at fault.

---

## Try It

Run `curl -v https://example.com/`. Watch the output: DNS lookup, TCP connection, TLS handshake, HTTP request, HTTP response. Each line is one step in the chain.

---

## What You Need to Understand

- a network request crosses DNS, TCP, TLS (if HTTPS), and HTTP
- each layer adds its own concern: names, connections, encryption, data
- failures can happen at any layer
- tools like `curl -v` show each step

---

## Exercise

Trace `curl http://localhost:8000/products`. List each step: DNS (or not, since it is localhost), TCP handshake, HTTP request, HTTP response.

---

## Checkpoint

Explain, in your own words:

1. What happens when you visit a URL, step by step?
2. What does each layer do?
3. Where can the request fail?
