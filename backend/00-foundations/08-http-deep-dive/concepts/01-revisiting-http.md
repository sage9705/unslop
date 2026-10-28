# Revisiting HTTP

*`00-foundations/08-http-deep-dive/concepts/01-revisiting-http.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You built an HTTP server. Now let's look at HTTP more precisely. What is it, really?

---

## HTTP Is an Application Protocol

HTTP (Hypertext Transfer Protocol) is an **application-layer protocol**. It runs on top of TCP (transport layer), which runs on top of IP (internet layer). HTTP defines how clients and servers exchange messages at the application level: what a request looks like, what a response looks like, what methods mean, what status codes indicate.

---

## HTTP Is Client-Server

HTTP is strictly client-server. The client always initiates. The server always responds. The server never sends a message the client did not request. There is no server-initiated communication in plain HTTP (that requires WebSockets or similar, a later topic).

---

## HTTP Is Stateless

Each HTTP exchange is independent. The server does not remember previous requests from the same client. If the server needs to remember something (a logged-in user, a shopping cart), it sends a token to the client (a cookie), and the client sends it back with every request.

---

## HTTP Uses Requests and Responses

Every exchange is one request from the client and one response from the server. The request says what the client wants. The response says what happened and carries any data.

---

## Where This Shows Up

Your shop server is an HTTP server. A browser or `curl` is the HTTP client. Each `curl http://localhost:8000/products` is one HTTP request; the JSON your server returns is one HTTP response.

---

## Try It

Run `curl -v http://localhost:8000/products`. Read the output: the request your client sent, the response the server returned. Identify the request line, headers, body, status line, response headers, and response body.

---

## What You Need to Understand

- HTTP is an application-layer protocol on top of TCP/IP
- HTTP is client-server: client initiates, server responds
- HTTP is stateless: each exchange is independent
- every exchange is one request and one response

---

## Exercise

Draw the HTTP exchange: client sends request, server sends response. Label the request line, headers, and body on the client side; the status line, headers, and body on the server side.

---

## Checkpoint

Explain, in your own words:

1. What layer of the network stack does HTTP live in?
2. What does it mean that HTTP is client-server?
3. What does it mean that HTTP is stateless?
