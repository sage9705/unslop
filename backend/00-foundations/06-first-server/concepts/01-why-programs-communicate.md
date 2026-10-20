# Why Programs Communicate

*`00-foundations/06-first-server/concepts/01-why-programs-communicate.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your programs have run alone so far. Why do they need to talk to each other?

---

## Programs Are Not Islands

A program that only talks to itself is limited. It can read a file, query a database, and print to the screen. But it cannot:

- Show a webpage to a browser.
- Let a mobile app place an order.
- Let two services share data.
- Let a frontend talk to a backend.

Real software is a conversation. One program asks, another answers. That conversation happens over the network, and HTTP is the language of that conversation.

---

## The Client and the Server

In every network conversation, one side asks and the other answers:

- The **client** makes requests. A browser, a mobile app, or `curl` is a client.
- The **server** waits for requests and sends responses. Your Python program will be a server.

The client does not need to know how the server works internally. It only needs to know the protocol: what to send and how to read the answer. That protocol is HTTP.

---

## Why This Matters

You are building backend software. Backend software is servers. Servers answer requests from clients. If you cannot make your program speak HTTP, your program cannot be a backend. Everything after this: databases, APIs, authentication, deployment all assume your program can talk over the network.

---

## Where This Shows Up

When you open the shop website, your browser is the client. It sends HTTP requests to a server. The server reads them, queries the database, and sends HTTP responses back. The browser displays the response. That round trip: request, process, response. It is every web interaction you have ever had.

---

## Try It

Open your browser and go to `https://example.com`. Your browser just sent an HTTP request. Open the developer tools (F12), go to the Network tab, and reload. You will see the request and the response: status code, headers, body. That is a client and server talking.

---

## What You Need to Understand

- programs communicate so they can share data and serve users
- the client makes requests; the server answers them
- HTTP is the protocol they use to talk
- the client does not need to know the server's internals, only the protocol

---

## Exercise

List three programs you use every day that act as clients. For each, name the kind of server they probably talk to: a browser talking to a web server, a phone app talking to an API server, a game talking to a matchmaking server.

---

## Checkpoint

Explain, in your own words:

1. Why do programs need to communicate instead of running alone?
2. What is the difference between a client and a server?
3. What role does HTTP play in that conversation?
