# IP Addresses

*`00-foundations/07-networking/concepts/04-ip-addresses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Every computer on a network has an address. What is an IP address?

---

## What an IP Address Is

An **IP address** identifies a device on a network. When one computer sends a message to another, it addresses the message to the destination's IP address. Routers use that address to deliver the message.

IP addresses come in two versions:
- **IPv4:** four numbers separated by dots, like `192.168.1.10`. Each number is 0-255.
- **IPv6:** eight groups of hexadecimal digits, like `2001:0db8::1`. IPv6 exists because IPv4 addresses ran out.

---

## IPv4 Format

`192.168.1.10` has four octets. Each octet is 8 bits, so the whole address is 32 bits. There are about 4.3 billion IPv4 addresses, which is not enough for every device on Earth.

---

## What an IP Address Identifies

An IP address identifies a **specific interface on a specific network**, not a person or a website. A computer with Wi-Fi and Ethernet has two interfaces and two IP addresses. A server in a data center has one public IP address.

---

## Where This Shows Up

Your shop server listens on `127.0.0.1` for local testing. When deployed, it gets a public IP address like `203.0.113.5`. Clients address their requests to that public IP, and the network routes them to the server.

---

## Try It

Run `ipconfig` (Windows) or `ifconfig`/`ip addr` (Linux/Mac). Find your IPv4 address. It probably looks like `192.168.x.x` or `10.x.x.x`. Those are private addresses (see the next concept).

---

## What You Need to Understand

- an IP address identifies a device interface on a network
- IPv4 uses dotted decimal (four numbers); IPv6 uses hexadecimal
- an IP address identifies an interface, not a person or website
- one computer can have multiple IP addresses (one per interface)

---

## Exercise

Run `ipconfig` or `ifconfig`. Write down your IPv4 address. Is it IPv4 or IPv6? Is it a private address (10.x.x.x, 172.16-31.x.x, or 192.168.x.x)?

---

## Checkpoint

Explain, in your own words:

1. What is an IP address?
2. What is the difference between IPv4 and IPv6?
3. What does an IP address identify?
