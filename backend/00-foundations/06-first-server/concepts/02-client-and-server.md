# Client and Server

*`00-foundations/06-first-server/concepts/02-client-and-server.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What exactly does a client do, and what exactly does a server do?

---

## The Client Makes Requests

A client starts the conversation. It knows what it wants, formats an HTTP request, sends it to a server, and waits for a response. Examples:

- A browser requesting a webpage.
- `curl` fetching data from an API.
- A Python script calling another service.

The client decides the method (GET, POST, etc.), the path, the headers, and any body. It then interprets the server's response: status code, headers, body.

---

## The Server Waits and Answers

A server starts before any client arrives. It opens a port on the network and listens. When a request arrives, the server reads it, decides what to do, and sends a response. Examples:

- A web server returning HTML.
- An API server returning JSON.
- Your Python program, after this section.

The server does not start the conversation. It only answers when a client speaks.

---

## Request and Response Are Paired

Every request gets exactly one response. The client sends a request; the server sends a response back on the same connection. The response always includes a status code telling the client whether the request succeeded, failed, or needs something else.

---

## Where This Shows Up

When you build the shop server, your Python program is the server. It listens on port 8000. A browser or `curl` is the client. The client asks for `/products`; the server answers with the product list as JSON.

---

## Try It

Run `curl -v http://example.com/`. `curl` is the client. It sends an HTTP request. The response comes back with headers and a body. `curl -v` shows you both sides of the conversation.

---

## What You Need to Understand

- the client starts the conversation; the server waits for it
- the client sends a request; the server sends a response
- every request gets one response
- the server does not initiate; it only answers

---

## Exercise

Describe a conversation between a weather app (client) and a weather service (server). What request does the app send? What response does it expect? What status code means success? What status code means the city was not found?

---

## Checkpoint

Explain, in your own words:

1. What does a client do?
2. What does a server do?
3. What does every request get from the server?
