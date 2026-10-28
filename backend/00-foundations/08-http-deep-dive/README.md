# 08 - HTTP Deep Dive

*`00-foundations/08-http-deep-dive/`, part of [Unslop](https://github.com/sage9705/unslop): don't be a vibe coder forever.*

## Overview

This section teaches HTTP in depth.

In `06-first-server` and `07-networking`, you built a server that speaks HTTP and learned how networks carry requests. But HTTP itself has subtleties: methods have semantics, status codes mean specific things, headers carry meaning, bodies have types, cookies create state on a stateless protocol, redirects move the client, caching avoids work, and connection behavior affects performance.

Here you will study HTTP precisely: message structure, request line, methods and semantics, status codes, headers, bodies, content types, URLs and query parameters, safety and idempotency, statelessness, cookies, redirects, caching, content negotiation, connection behavior, and the complete lifecycle of a request.

---

## Why This Matters

You can make a server that returns 200 for everything. That does not make it a good HTTP server. A well-behaved HTTP server uses the right method for the right action, the right status code for the right outcome, the right headers for caching and content type, and respects the protocol. Clients: browsers, mobile apps, other services rely on those conventions. If you break them, you break the web.

---

## What You'll Learn

| Area | Topics |
|---|---|
| **Message Structure** | revisiting HTTP, message structure, request line, bodies |
| **Methods & Semantics** | methods and semantics, safe and idempotent methods |
| **Status & Headers** | status codes, headers |
| **Content & URLs** | content types and MIME types, URL paths and query parameters |
| **State & Behavior** | stateless communication, cookies, redirects, connection behavior |
| **Performance & Correctness** | HTTP caching, content negotiation, the complete HTTP lifecycle |

---

## Learning Path

```mermaid
flowchart TD
    A[Revisiting HTTP] --> B[HTTP Message Structure]
    B --> C[HTTP Request Line]
    C --> D[HTTP Methods and Semantics]
    D --> E[HTTP Status Codes]
    E --> F[HTTP Headers]
    F --> G[Request and Response Bodies]
    G --> H[Content Types and MIME Types]
    H --> I[URL Paths and Query Parameters]
    I --> J[Safe and Idempotent Methods]
    J --> K[Stateless Communication]
    K --> L[Cookies]
    L --> M[Redirects]
    M --> N[HTTP Caching]
    N --> O[Content Negotiation]
    O --> P[Connection Behavior]
    P --> Q[The Complete HTTP Lifecycle]
```

Each concept builds on the one before it. You need message structure before methods, methods before safety and idempotency, headers before caching, and all of it before the complete lifecycle.

---

## Where This Fits

`08-http-deep-dive/` follows `07-networking/` inside `00-foundations/`. It draws on earlier sections. From `06-first-server`, it assumes clients, servers, requests, responses, methods, and status codes. From `07-networking`, it assumes TCP, sockets, DNS, and how a request travels the network. Here you go deeper into HTTP itself.

---

## How to Learn

For each concept, follow the same loop:

1. **Understand** what the HTTP specification says and why.
2. **Try it** with real tools: `curl`, browser developer tools, your own server.
3. **Break it on purpose**: send the wrong method, the wrong status code, a bad content type.
4. **Fix it**, and notice exactly what changed.

HTTP fails in quiet ways. A `POST` used where `GET` belongs breaks caching and bookmarks. A `200` used for an error confuses clients. A missing `Content-Type` means the client does not know how to read the body. Inspecting real HTTP traffic builds the habit that catches those.

---

## Getting Unstuck

The [Mozilla MDN HTTP documentation](https://developer.mozilla.org/en-US/docs/Web/HTTP) and the [HTTP specification (RFC 9110)](https://httpwg.org/specs/rfc9110.html) are the authoritative references. Your browser's developer tools (Network tab) show real requests and responses.

The quickest check of all is `curl -v`. It shows every request header, response header, and status code.

---

## What You Should Be Able to Do

By the end of this section, you should be able to:

- explain the parts of an HTTP request and response
- choose the right HTTP method for each action and explain its semantics
- return the right status code for each outcome
- use headers correctly: `Content-Type`, `Cache-Control`, `Set-Cookie`, `Location`
- explain safe and idempotent methods
- explain how cookies add state to a stateless protocol
- follow and issue redirects
- implement HTTP caching with `Cache-Control` and `ETag`
- perform content negotiation with `Accept` and `Content-Type`
- explain persistent connections and the complete HTTP lifecycle

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | the mental models and the HTTP details, from message structure through the complete lifecycle |
| `tools/` | hands-on guides for `curl`, inspecting responses, headers, methods, and browser requests |
| `examples/` | eight complete, working demonstrations of HTTP behaviors |
| `exercises/` | ten practice problems you complete yourself |
| `projects/` | one larger project: an HTTP playground |
| `debugging/` | broken HTTP scenarios reported as symptoms, to investigate and fix |
| `checkpoint.md` | a self check, with a new task you complete on your own |

---

## The Real Goal

The most important thing you're learning here goes beyond headers:

> Can you build an HTTP server that behaves the way the web expects, so clients can rely on it?

Every backend system speaks HTTP. Methods, status codes, headers, caching, cookies: they are all the vocabulary of a well-behaved server. HTTP is where you learn to speak it correctly before you ever touch a production API.

---

## Completion

You're ready to move on once you can explain HTTP message structure, choose methods and status codes deliberately, use headers correctly, handle cookies and redirects, implement caching, and trace a complete request lifecycle without looking anything up.

**Next:** the next module in the Foundations path, where everything you build speaks HTTP properly.
