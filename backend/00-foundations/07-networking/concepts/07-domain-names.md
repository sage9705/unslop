# Domain Names

*`00-foundations/07-networking/concepts/07-domain-names.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You type `example.com`, not `93.184.216.34`. What is a domain name?

---

## What a Domain Name Is

A **domain name** is a human-readable name for a computer on the network: `example.com`, `google.com`, `shop.local`. People remember names better than numbers. Domain names are how we refer to servers, websites, and services.

---

## Why Domain Names Exist

IP addresses change. A server might move to a new host and get a new IP. A domain name can stay the same while the IP behind it changes. Domain names are also easier to type, remember, and share than `203.0.113.5`.

---

## Domain Name Structure

A domain name has parts, read right to left:
- `example.com`: `com` is the top-level domain (TLD), `example` is the second-level domain.
- `shop.example.com`: `shop` is a subdomain of `example.com`.

---

## Where This Shows Up

Your browser types `shop.example.com`. The network needs `93.184.216.34` to actually send packets. DNS (next concept) turns the name into the address.

---

## Try It

Run `nslookup example.com` (Windows/Linux/Mac). It shows the IP address(es) for `example.com`. Run it again for `google.com`. Notice different names have different addresses.

---

## What You Need to Understand

- a domain name is a human-readable name for a computer
- domain names are easier to remember than IP addresses
- domain names can stay the same while the IP changes
- structure: subdomain, second-level domain, top-level domain

---

## Exercise

Write down three domain names you use regularly. For each, guess what kind of server it points to: a web server, an API server, a mail server.

---

## Checkpoint

Explain, in your own words:

1. What is a domain name?
2. Why do we use domain names instead of IP addresses?
3. What are the parts of `shop.example.com`?
