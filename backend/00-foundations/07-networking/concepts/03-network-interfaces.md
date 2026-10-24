# Network Interfaces

*`00-foundations/07-networking/concepts/03-network-interfaces.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your computer connects to networks. What is a network interface?

---

## What a Network Interface Is

A **network interface** is a point where your computer connects to a network. It can be physical (an Ethernet port, a Wi-Fi card) or virtual (a loopback interface, a VPN tunnel, a Docker bridge). Each interface has its own address and can send and receive messages independently.

---

## The Loopback Interface

Every computer has a **loopback interface**, usually named `lo` or `lo0`. Its address is `127.0.0.1` (IPv4) or `::1` (IPv6). It is called loopback because messages sent to it come right back to the same machine. It is used for local communication and testing.

---

## Other Interfaces

Your computer may have:
- `eth0` or `en0`: Ethernet or Wi-Fi, connecting to your local network.
- `wlan0`: Wi-Fi.
- Virtual interfaces from Docker, VPNs, or virtual machines.

Each has its own IP address on the network it connects to.

---

## Where This Shows Up

When your server listens on `localhost:8000`, it only listens on the loopback interface. Clients on the same machine can reach it. Clients on other machines cannot, because the server is not listening on the Ethernet or Wi-Fi interface. To let other machines reach it, the server must listen on `0.0.0.0` (all interfaces) or on the specific interface's IP address.

---

## Try It

Run `ipconfig` (Windows) or `ifconfig` (Linux/Mac). List your interfaces. Find the loopback address (`127.0.0.1`) and your local network address (something like `192.168.x.x`).

---

## What You Need to Understand

- a network interface is where your computer connects to a network
- interfaces can be physical (Ethernet, Wi-Fi) or virtual (loopback, VPN)
- the loopback interface (`127.0.0.1`) is for local communication
- other interfaces connect to your local network and beyond

---

## Exercise

Run `ipconfig` or `ifconfig`. List every interface and its IP address. Which one is the loopback? Which one connects to your local network?

---

## Checkpoint

Explain, in your own words:

1. What is a network interface?
2. What is the loopback interface, and what is its address?
3. Why does a server listening on `localhost` reject connections from other machines?
