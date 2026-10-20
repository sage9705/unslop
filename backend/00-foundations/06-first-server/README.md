# 06 - First Server

*`00-foundations/06-first-server/`, part of [Unslop](https://github.com/sage9705/unslop): don't be a vibe coder forever.*

## Overview

This section teaches your programs to talk over the network.

So far your programs have run in isolation, reading files and databases on one machine. Real software is not isolated. Programs communicate constantly: your browser talks to an API, your API talks to a database, services talk to each other. The foundation of all that communication is HTTP.

Here you will build your first HTTP server from scratch with Python. You will read requests, send responses, return JSON, handle different methods and paths, read request bodies, and route requests. Everything builds on the shop you already know: catalog, orders, customers.

---

## Why This Matters

Every backend system is a server. A server is just a program that waits for requests and answers them. If you cannot write a server, you cannot build a backend. Understanding what a request is, what a response is, and how methods and status codes work: this is the difference between using a framework blindly and knowing exactly what your code does on the wire.

---

## What You'll Learn

| Area | Topics |
|---|---|
| **HTTP Foundations** | why programs communicate, client and server, what is HTTP, requests and responses |
| **HTTP Details** | URLs, HTTP methods, status codes, headers, request bodies, JSON over HTTP |
| **Routing & Handling** | query and path parameters, routing, how a server handles requests |
| **Building a Server** | Python HTTP server from scratch |

---

## Learning Path

```mermaid
flowchart TD
    A[Why Programs Communicate] --> B[Client & Server]
    B --> C[What Is HTTP]
    C --> D[Requests & Responses]
    D --> E[Understanding URLs]
    E --> F[HTTP Methods]
    F --> G[HTTP Status Codes]
    G --> H[HTTP Headers]
    H --> I[Request Bodies]
    I --> J[JSON Over HTTP]
    J --> K[Query & Path Parameters]
    K --> L[Routing]
    L --> M[How a Server Handles Requests]
    M --> N[Python HTTP Server]
```

Each concept builds on the one before it. You need requests before methods, methods before status codes, status codes before routing, and routing before building a server.

---

## Where This Fits

`06-first-server/` follows `05-databases/` inside `00-foundations/`. It draws on earlier sections. From `01-programming`, it assumes functions and exceptions. From `03-files-and-data`, it assumes reading and writing files and JSON. From `05-databases`, it assumes you can store and query data. A server brings all of that together: it receives requests over the network, reads or writes data, and sends responses back.

---

## How to Learn

For each concept, follow the same loop:

1. **Understand** what happens on the wire when a browser or program sends a request.
2. **Try it** with a real server and a real client: `curl`, your browser, Python's `urllib`.
3. **Break it on purpose**: send a bad method, a bad path, a malformed body.
4. **Fix it**, and notice exactly what changed.

Servers fail in quiet ways. A missing header means the client does not know how to read the body. A wrong status code means the client thinks the request failed when it succeeded. Inspecting real requests and responses builds the habit that catches those.

---

## Getting Unstuck

The [Mozilla MDN HTTP documentation](https://developer.mozilla.org/en-US/docs/Web/HTTP) is the best reference for HTTP concepts. The [Python `http.server` module reference](https://docs.python.org/3/library/http.server.html) covers building a server from the standard library.

The quickest check of all is `curl -v`. It shows every request header, response header, and status code. Whatever your server is doing, `curl -v` tells you the truth about the conversation.

---

## What You Should Be Able to Do

By the end of this section, you should be able to:

- explain what a client and server are, and how HTTP connects them
- read and write HTTP requests and responses: method, path, headers, body, status code
- explain what a URL is made of: scheme, host, port, path, query
- use the common HTTP methods: GET, POST, PUT, PATCH, DELETE
- interpret common status codes: 200, 201, 204, 400, 404, 500
- send and receive JSON over HTTP
- handle query parameters and path parameters
- route requests to different handlers based on method and path
- build an HTTP server from scratch with Python's `http.server`

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | the mental models and the HTTP details, from why programs communicate through Python HTTP server |
| `examples/` | six complete, working servers demonstrating each core flow |
| `exercises/` | seven practice servers you build yourself |
| `projects/` | one larger project: a personal task API |
| `debugging/` | broken servers reported as symptoms, to investigate and fix |
| `checkpoint.md` | a self check, with a new task you complete on your own |

---

## The Real Goal

The most important thing you're learning here goes beyond HTTP:

> Can you look at a network conversation between two programs and know exactly what each side said, and why?

Every backend system is a conversation. Requests and responses, methods and status codes, headers and bodies: they are all the vocabulary of that conversation. HTTP is where you learn to speak it before you ever touch a production API.

---

## Completion

You're ready to move on once you can build an HTTP server from scratch, handle GET and POST, return JSON, route by path and method, and interpret status codes and headers without looking anything up.

**Next:** the next module in the Foundations path, where every program you build can be a server that other programs talk to.
