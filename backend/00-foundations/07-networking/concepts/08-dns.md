# DNS

*`00-foundations/07-networking/concepts/08-dns.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You type `example.com`. How does your computer learn the IP address?

---

## What DNS Is

**DNS** (Domain Name System) is the system that turns domain names into IP addresses. It is like a phone book for the internet: you look up a name, and it gives you the number.

Without DNS, you would have to memorize the IP address of every website you visit.

---

## How DNS Works

1. Your computer asks its configured DNS resolver (usually your ISP or `8.8.8.8`).
2. The resolver asks a series of DNS servers: root, TLD, authoritative.
3. Each server knows part of the answer. The authoritative server knows the IP for `example.com`.
4. The resolver returns the IP address to your computer.
5. Your computer can now send packets to that IP.

---

## Caching

DNS results are cached at many levels: your browser, your operating system, your router, your ISP. Caching makes lookups faster but means changes to DNS take time to spread (called **propagation**).

---

## Where This Shows Up

You type `shop.example.com`. Your computer asks DNS, gets `203.0.113.5`, then sends an HTTP request to that IP. If DNS fails, you cannot reach the server even if the server is fine.

---

## Try It

Run `nslookup example.com` (Windows/Linux/Mac). It shows the DNS resolver used and the IP address(es) returned. Run `nslookup example.com 8.8.8.8` to ask Google's DNS directly.

---

## What You Need to Understand

- DNS turns domain names into IP addresses
- the lookup chain: resolver, root, TLD, authoritative server
- DNS results are cached at many levels
- if DNS fails, you cannot reach a server by name even if the server is fine

---

## Exercise

Run `nslookup example.com`. Write down the IP address. Then `ping` that IP. Does it respond?

---

## Checkpoint

Explain, in your own words:

1. What does DNS do?
2. What is the chain of servers a DNS query goes through?
3. What is DNS caching, and what is propagation?
