# Ports and Network Endpoints

*`00-foundations/07-networking/concepts/09-ports-and-network-endpoints.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

An IP address gets a packet to a computer. How does the packet find the right program on that computer?

---

## What a Port Is

A **port** is a number (0-65535) that identifies a specific program or service on a computer. The IP address gets the packet to the right computer. The port gets it to the right program.

---

## Network Endpoints

A **network endpoint** is the combination of an IP address and a port: `192.168.1.50:8000`. It uniquely identifies one program on one machine. Two programs on the same machine can use different ports. Two computers can use the same port because they have different IP addresses.

---

## Well-Known Ports

Some ports are convention:
- `80`: HTTP
- `443`: HTTPS
- `22`: SSH
- `53`: DNS
- `8000`, `8080`, `3000`: common development servers

Your shop server on `localhost:8000` uses port 8000.

---

## Where This Shows Up

Your browser connects to `example.com:443` for HTTPS. DNS gives `example.com`'s IP, and port 443 tells the server which program (the web server) should handle the request.

---

## Try It

Run `netstat -an` (Windows/Linux/Mac). It shows every connection and listening port on your machine. Find your server's port in the list.

---

## What You Need to Understand

- a port identifies a program on a computer
- ports range from 0 to 65535
- a network endpoint is IP + port
- well-known ports: 80 (HTTP), 443 (HTTPS), 22 (SSH), 53 (DNS)

---

## Exercise

Run `netstat -an`. List three listening ports and what program you think uses each.

---

## Checkpoint

Explain, in your own words:

1. What is a port?
2. What is a network endpoint?
3. Why do two programs on the same machine need different ports?
