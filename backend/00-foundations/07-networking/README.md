# 07: Networking

*`00-foundations/07-networking/`, part of [Unslop](https://github.com/sage9705/unslop): don't be a vibe coder forever.*

## Overview

This section teaches your programs to talk across a network.

In `06-first-server`, you built an HTTP server that runs on one machine and answers requests from clients on the same machine. But real software spans many machines. Your browser talks to a server in another city. Your API talks to a database on a different host. A microservice calls another microservice. All of that happens over a network.

Here you will learn how networks actually work: IP addresses, ports, DNS, routing, TCP, UDP, sockets, and how to trace a request from your browser to a server and back. You will use real tools like `ipconfig`, `ping`, `nslookup`, `netstat`, and `curl` to see what is happening on the wire.

---

## Why This Matters

Every backend system runs on a network. If you cannot reason about IP addresses, ports, DNS, and TCP, you cannot debug why a server is unreachable, why a connection is refused, or why a request times out. Networking is where abstractions meet physical reality: cables, routers, switches, and packets. Understanding it means you can diagnose failures instead of guessing.

---

## What You'll Learn

| Area | Topics |
|---|---|
| **Foundations** | why networks exist, local vs remote communication, network interfaces |
| **Addresses** | IP addresses, private vs public IP, domain names, DNS |
| **How Data Moves** | routing, network layers, transport protocols, TCP, UDP |
| **Sockets & Tools** | sockets, tracing a network request, finding your IP, testing connectivity, DNS lookup, inspecting connections, observing HTTP traffic |

---

## Learning Path

```mermaid
flowchart TD
    A[Why Networks Exist] --> B[Local vs Remote]
    B --> C[Network Interfaces]
    C --> D[IP Addresses]
    D --> E[Private & Public IP]
    E --> F[How Routing Works]
    F --> G[Domain Names]
    G --> H[DNS]
    H --> I[Ports & Network Endpoints]
    I --> J[Network Layers]
    J --> K[Transport Protocols]
    K --> L[TCP Fundamentals]
    L --> M[UDP Fundamentals]
    M --> N[Sockets]
    N --> O[Tracing a Network Request]
```

Each concept builds on the one before it. You need IP addresses before routing, DNS before domain names, network layers before TCP, and TCP before sockets.

---

## Where This Fits

`07-networking/` follows `06-first-server/` inside `00-foundations/`. It draws on earlier sections. From `06-first-server`, it assumes clients, servers, requests, responses, HTTP methods, and status codes. Networking explains what happens under the hood when your HTTP server talks to a client across a real network.

---

## How to Learn

For each concept, follow the same loop:

1. **Understand** what the network is doing: packets, addresses, routes, connections.
2. **Try it** with real tools: `ipconfig`, `ping`, `nslookup`, `netstat`, `curl`.
3. **Break it on purpose**: disconnect the network, block a port, use a wrong IP.
4. **Fix it**, and notice exactly what changed.

Networks fail in quiet ways. A DNS lookup succeeds but the server is down. A server is running but on the wrong port. A firewall blocks the connection without telling you. Using real tools to inspect what is happening builds the habit that catches those.

---

## Getting Unstuck

The [TCP/IP Guide](http://www.tcpipguide.com/) and the [Mozilla MDN networking documentation](https://developer.mozilla.org/en-US/docs/Web/Performance/How-browsers-work) explain how networks and DNS work. Your operating system's `ipconfig /all`, `ping`, `nslookup`, and `netstat` are the most important tools.

The quickest check of all is `ping`. It tells you whether a host is reachable and how long a packet takes to come back.

---

## What You Should Be Able to Do

By the end of this section, you should be able to:

- find your own IP address and network interfaces
- explain the difference between private and public IP addresses
- explain how DNS turns a domain name into an IP address
- explain how routing moves packets between networks
- explain the difference between TCP and UDP
- use sockets to create a TCP client and server
- trace a network request from browser to server and back
- use `ping`, `nslookup`, `netstat`, and `curl` to diagnose network problems

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | the mental models, from why networks exist through tracing a request |
| `tools/` | hands-on guides for `ipconfig`, `ping`, `nslookup`, `netstat`, and `curl` |
| `examples/` | five complete, working demonstrations of network inspection |
| `exercises/` | seven practice problems you complete yourself |
| `projects/` | one larger project: a network inspector |
| `debugging/` | broken network scenarios reported as symptoms, to investigate and fix |
| `checkpoint.md` | a self check, with a new task you complete on your own |

---

## The Real Goal

The most important thing you're learning here goes beyond packets:

> Can you look at a network failure and know where in the stack it happened, and why?

Every backend system runs on a network. DNS, routing, TCP, sockets: they are all the foundation beneath your HTTP server. Networking is where you learn to read that foundation before you ever touch a production deployment.

---

## Completion

You're ready to move on once you can find your IP address, explain DNS, distinguish TCP from UDP, build a TCP client and server, and diagnose a connection failure using real tools without looking anything up.

**Next:** the next module in the Foundations path, where everything you build runs on a network you understand.
