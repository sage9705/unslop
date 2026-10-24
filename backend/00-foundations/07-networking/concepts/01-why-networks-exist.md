# Why Networks Exist

*`00-foundations/07-networking/concepts/01-why-networks-exist.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your programs have run on one machine. Why do they need a network at all?

---

## Programs on One Machine Are Limited

A program on one computer can read files, query a local database, and print to the screen. But it cannot:

- Let a browser in another city use your API.
- Let a mobile app place an order.
- Let two services on different hosts share data.
- Let a frontend talk to a backend that lives elsewhere.

Real software is distributed. Programs run on many machines and must talk to each other. A network is what makes that possible.

---

## What a Network Does

A network connects many computers so they can send messages to each other. It handles:

- **Addressing.** Every computer gets an address so messages can find it.
- **Routing.** Messages travel through routers and switches to reach their destination.
- **Delivery.** The network ensures a message sent from one computer arrives at another.

Without a network, your server is trapped on your machine. With a network, anyone can reach it.

---

## Where This Shows Up

When you open the shop website, your browser is on your machine. The shop server is on a machine in a data center. A network carries your requests to the server and carries responses back. That round trip: request across the network, response back. It is every web interaction you have ever had.

---

## Try It

Open `https://example.com` in your browser. Your browser sent a message across the internet to a machine you have never seen, and got a response back. That is a network at work.

---

## What You Need to Understand

- networks connect many computers so they can send messages
- networks handle addressing, routing, and delivery
- without a network, your server is trapped on one machine
- real software is distributed across many machines

---

## Exercise

List three programs you use every day that need a network. For each, name what other machine it probably talks to: a browser talking to a web server, a phone app talking to an API server, a game talking to a matchmaking server.

---

## Checkpoint

Explain, in your own words:

1. Why do networks exist?
2. What three things does a network handle?
3. What limits a program that has no network?
