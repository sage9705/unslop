# Stateless Communication

*`00-foundations/08-http-deep-dive/concepts/11-stateless-communication.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

HTTP is stateless. What does that mean, and how do servers remember anything?

---

## What Stateless Means

HTTP is **stateless**: each request is independent. The server does not remember previous requests from the same client. It does not know if it has seen this client before. Every request must contain all the information the server needs to handle it.

---

## Why Stateless Is Useful

Stateless servers are simple and scalable. Any server can handle any request; no server needs to remember clients. Load balancers can distribute requests freely. Servers can be restarted without losing client state (because they never had any).

---

## The Problem

Some things need state: a logged-in user, a shopping cart, a session. If the server does not remember, how does it know who is making the request?

---

## The Solution: Tokens

The server sends a token to the client (in a cookie or header), and the client sends it back with every request. The server uses the token to look up state on the server side (in a database or memory). The protocol is still stateless; the application adds state on top.

---

## Where This Shows Up

Your shop API might use a `session` cookie. After login, the server sends `Set-Cookie: session=abc123`. The browser sends `Cookie: session=abc123` with every request. The server looks up `abc123` to find the logged-in user.

---

## Try It

Use `curl` with cookies:

```bash
curl -c cookies.txt http://localhost:8000/login
curl -b cookies.txt http://localhost:8000/profile
```

The first saves cookies; the second sends them.

---

## What You Need to Understand

- HTTP is stateless: each request is independent
- stateless servers are simple and scalable
- state is added on top with tokens (cookies, headers)
- the server stores state; the client only holds the token

---

## Exercise

Explain how a shopping cart works with stateless HTTP. What does the server store? What does the client send with each request?

---

## Checkpoint

Explain, in your own words:

1. What does it mean that HTTP is stateless?
2. Why is stateless useful?
3. How do servers add state on top of stateless HTTP?
