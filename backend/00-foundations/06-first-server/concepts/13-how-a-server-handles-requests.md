# How a Server Handles Requests

*`00-foundations/06-first-server/concepts/13-how-a-server-handles-requests.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Inside your server, what happens from the moment a request arrives until the response is sent?

---

## The Request Lifecycle

1. **Listen:** The server opens a socket and waits for connections.
2. **Accept:** A client connects; the server accepts the connection.
3. **Read:** The server reads the request: method, path, headers, body.
4. **Route:** The server matches method + path to a handler.
5. **Handle:** The handler runs, possibly reading or writing data.
6. **Respond:** The server sends status code, headers, and body.
7. **Close or keep alive:** The connection closes or waits for the next request.

---

## One Request at a Time (for now)

A simple server handles one request at a time. While handling one request, other clients wait. This is fine for learning. Production servers handle many requests at once with threads or async (a later topic).

---

## Errors in the Handler

If the handler crashes, the server should return 500 Internal Server Error, not crash entirely. A good server catches exceptions in the handler and sends a proper error response.

---

## Where This Shows Up

Your Python server subclasses `BaseHTTPRequestHandler`. It overrides `do_GET`, `do_POST`, etc. Each method reads the request, routes, handles, and responds. The server framework (HTTPServer) handles steps 1-3 and 6-7; your handler handles 4-5.

---

## Try It

Add a `print` statement at the start of each `do_*` method in your server. Send requests and watch the order: request arrives, method runs, response sent.

---

## What You Need to Understand

- the request lifecycle: listen, accept, read, route, handle, respond
- a simple server handles one request at a time
- handler errors should become 500, not a server crash
- your handler code runs in the route-and-handle steps

---

## Exercise

Write out the lifecycle for `GET /products/5` in your server: what happens at each of the seven steps?

---

## Checkpoint

Explain, in your own words:

1. What are the seven steps of handling a request?
2. What does your handler do versus what does the server framework do?
3. What should happen if the handler crashes?
