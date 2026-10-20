# What Is HTTP

*`00-foundations/06-first-server/concepts/03-what-is-http.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

HTTP is everywhere. What is it, exactly?

---

## HTTP Is a Protocol

**HTTP** (Hypertext Transfer Protocol) is a set of rules for how two programs exchange messages over a network. It defines:

- How a client formats a request.
- How a server formats a response.
- What headers mean.
- What status codes indicate.

HTTP does not care what language either program is written in. A Python server can talk to a JavaScript browser. A Go server can talk to a Python client. The protocol is the shared language.

---

## Request-Response Cycle

HTTP is built on a request-response cycle:

1. The client opens a connection to the server.
2. The client sends a request.
3. The server processes the request.
4. The server sends a response.
5. The connection may close or stay open for more requests.

Each cycle is independent. The server does not remember the client between requests unless it uses cookies or sessions (a later topic).

---

## Stateless

HTTP is **stateless**: each request is treated as new. The server does not remember what happened in the last request from the same client. If the server needs to remember (a logged-in user, a shopping cart), it sends a token to the client, and the client sends it back with every request.

---

## Where This Shows Up

Every time you load a page, submit a form, or click a button, your browser makes an HTTP request. The server answers with HTML, JSON, an image, or a redirect. Your backend server will be one of those servers answering those requests.

---

## Try It

Run `curl -v http://example.com/` and read the output line by line:

- The first lines are the request `curl` sent.
- The lines after are the response: status line, headers, blank line, body.

That is HTTP in action.

---

## What You Need to Understand

- HTTP is a protocol: shared rules for exchanging messages
- it defines request format, response format, headers, and status codes
- the request-response cycle: client sends, server answers
- HTTP is stateless: each request is independent

---

## Exercise

Draw the request-response cycle as a sequence: client sends request, server processes, server sends response. Label each part: method, path, status code, headers, body.

---

## Checkpoint

Explain, in your own words:

1. What is HTTP?
2. What is the request-response cycle?
3. What does it mean that HTTP is stateless?
