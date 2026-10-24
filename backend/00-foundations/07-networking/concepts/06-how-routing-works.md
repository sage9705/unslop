# How Routing Works

*`00-foundations/07-networking/concepts/06-how-routing-works.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A packet leaves your computer. How does it find its way to a server in another city?

---

## What Routing Is

**Routing** is the process of moving packets from one network to another until they reach their destination. Routers are the devices that do this. Each router looks at a packet's destination IP address and decides which connection to send it over next.

---

## Hop by Hop

A packet does not go directly from your computer to the destination. It goes through a series of routers, called **hops**:

```
your computer -> home router -> ISP router -> ... -> destination server
```

Each hop forwards the packet closer to its destination. A typical internet path crosses 5-15 hops.

---

## Routing Tables

Each router has a **routing table**: a list of rules that say "for destinations matching this range, send the packet over that connection." If a router does not know how to reach a destination, it sends the packet to a **default gateway**, a router that knows more.

---

## Where This Shows Up

When you request `https://example.com`, your packet goes: your computer, your home router, your ISP's routers, several backbone routers, and finally the server. Each hop decides where to send it next based on the destination IP address.

---

## Try It

Run `tracert example.com` (Windows) or `traceroute example.com` (Linux/Mac). You will see every hop between your computer and the destination, with the time each hop takes.

---

## What You Need to Understand

- routing moves packets from one network to another until they reach their destination
- routers forward packets hop by hop
- each router uses a routing table to decide where to send a packet
- the default gateway handles destinations the router does not know

---

## Exercise

Run `tracert` or `traceroute` to a website. Count the hops. Write down the first hop (your router) and the last hop (the destination).

---

## Checkpoint

Explain, in your own words:

1. What is routing?
2. What is a hop?
3. What does a routing table do?
