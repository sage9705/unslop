# Cookies

*`00-foundations/08-http-deep-dive/concepts/12-cookies.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How does a server remember a client across requests?

---

## What a Cookie Is

A **cookie** is a small piece of data the server asks the client to store and send back with future requests. It is the primary way to add state to stateless HTTP.

---

## How Cookies Work

1. The server sends `Set-Cookie: name=value` in a response header.
2. The client stores the cookie.
3. The client sends `Cookie: name=value` in a request header with future requests to the same server.

---

## Cookie Attributes

Cookies can have attributes:
- `Expires` or `Max-Age`: when the cookie expires.
- `Path`: which paths the cookie applies to.
- `Domain`: which domains the cookie applies to.
- `HttpOnly`: the cookie cannot be read by JavaScript (prevents XSS theft).
- `Secure`: the cookie is only sent over HTTPS.
- `SameSite`: controls whether the cookie is sent with cross-site requests.

---

## Where This Shows Up

Your shop API sets `Set-Cookie: session=abc123` after login. The browser sends `Cookie: session=abc123` with every request. The server looks up `abc123` to find the user.

---

## Try It

Use `curl` with cookies:

```bash
curl -c cookies.txt -i http://localhost:8000/login
curl -b cookies.txt -i http://localhost:8000/profile
```

The first saves cookies from the response. The second sends them in the request.

---

## What You Need to Understand

- a cookie is data the server asks the client to store and return
- `Set-Cookie` sets a cookie; `Cookie` sends it back
- cookies add state to stateless HTTP
- attributes control expiry, scope, and security

---

## Exercise

Write the `Set-Cookie` header for a session cookie named `session` with value `abc123` that expires in one hour and is HttpOnly and Secure. Then write the `Cookie` header the client sends back.

---

## Checkpoint

Explain, in your own words:

1. What is a cookie?
2. How do `Set-Cookie` and `Cookie` headers work?
3. What do `HttpOnly` and `Secure` do?
