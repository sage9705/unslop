# Network Layers

*`00-foundations/07-networking/concepts/10-network-layers.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Networking is complex. How is it organized?

---

## The Layer Model

Networking is organized in **layers**. Each layer handles one concern and talks to the layer above and below it. The most common model is TCP/IP with four layers:

| Layer | What It Does | Example |
|---|---|---|
| Application | user-facing protocols | HTTP, DNS |
| Transport | end-to-end delivery | TCP, UDP |
| Internet | addressing and routing | IP |
| Link | physical connection | Ethernet, Wi-Fi |

---

## How a Message Moves Through Layers

When you send an HTTP request:
1. **Application:** your browser creates an HTTP request.
2. **Transport:** TCP breaks it into segments and numbers them.
3. **Internet:** IP wraps each segment in a packet with source and destination addresses.
4. **Link:** Ethernet turns each packet into frames and sends them over wires or Wi-Fi.

At the destination, the layers run in reverse: link, internet, transport, application.

---

## Encapsulation

Each layer wraps the layer above's data in its own header. IP wraps TCP. TCP wraps HTTP. That wrapping is called **encapsulation**. Each layer adds its own information (addresses, ports, sequence numbers) without knowing what is inside.

---

## Where This Shows Up

Your `curl` request is application layer. TCP makes sure it arrives in order. IP makes sure it reaches the right machine. Ethernet puts it on the wire. All four layers work together for every request.

---

## Try It

Run `curl -v http://localhost:8000/`. Think about each layer: the HTTP request (application), the TCP connection (transport), the IP packet (internet), the Ethernet frame (link).

---

## What You Need to Understand

- networking is organized in layers: application, transport, internet, link
- each layer handles one concern and wraps the layer above
- encapsulation means each layer adds its own header
- at the destination, layers run in reverse

---

## Exercise

Draw the four layers. For `GET /products`, write what each layer adds: HTTP headers, TCP ports, IP addresses, Ethernet MAC addresses.

---

## Checkpoint

Explain, in your own words:

1. What are the four network layers?
2. What does each layer do?
3. What is encapsulation?
