# Private and Public IP

*`00-foundations/07-networking/concepts/05-private-and-public-ip.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Some IP addresses work only inside your home network. Others work on the whole internet. What is the difference?

---

## Private IP Addresses

**Private IP addresses** are used inside a local network: your home, office, or data center. They are not routable on the public internet. Routers on the internet will not deliver a packet to a private address.

Private ranges:
- `10.0.0.0` to `10.255.255.255`
- `172.16.0.0` to `172.31.255.255`
- `192.168.0.0` to `192.168.255.255`

Your laptop probably has an address like `192.168.1.15`. That is private. Only devices on your Wi-Fi can reach it directly.

---

## Public IP Addresses

**Public IP addresses** are routable on the public internet. Any device on the internet can send a packet to a public address. Your home router has one public address. Every device inside your home shares it.

---

## NAT: Sharing One Public Address

Because there are not enough IPv4 addresses, your home uses **NAT** (Network Address Translation). Your router has one public address. Devices inside have private addresses. When a device sends a packet out, the router replaces the private address with its public address. When a response comes back, the router forwards it to the right device.

---

## Where This Shows Up

Your shop server on `192.168.1.50` is private. Only devices on your Wi-Fi can reach it. To let the whole internet reach it, you deploy it to a host with a public IP address, or you set up port forwarding on your router to send incoming traffic to your server's private address.

---

## Try It

Run `ipconfig` or `ifconfig`. Find your local address. Is it `10.x.x.x`, `172.16-31.x.x`, or `192.168.x.x`? If so, it is private. Then visit `https://ifconfig.me` or `https://icanhazip.com` to see your public address.

---

## What You Need to Understand

- private IPs work only inside a local network
- public IPs work on the whole internet
- private ranges: `10.x.x.x`, `172.16-31.x.x`, `192.168.x.x`
- NAT lets many private devices share one public address

---

## Exercise

Your laptop has address `192.168.1.15`. Your friend's laptop on a different Wi-Fi has `192.168.1.20`. Can your friend reach your laptop directly? Why or why not?

---

## Checkpoint

Explain, in your own words:

1. What is a private IP address?
2. What is a public IP address?
3. What does NAT do?
