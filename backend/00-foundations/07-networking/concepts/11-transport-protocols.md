# Transport Protocols

*`00-foundations/07-networking/concepts/11-transport-protocols.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The internet layer gets packets to a computer. How does the transport layer get them to the right program, reliably or not?

---

## What a Transport Protocol Does

The **transport layer** provides end-to-end communication between programs on different computers. It handles ports, ordering, and reliability. The two main protocols are **TCP** and **UDP**.

---

## TCP: Reliable, Ordered

**TCP** (Transmission Control Protocol) guarantees:
- **Reliability:** lost packets are retransmitted.
- **Ordering:** packets arrive in the order sent.
- **Flow control:** the sender does not overwhelm the receiver.

TCP is a **connection**: both sides set up a connection before sending data, and tear it down when done. HTTP uses TCP.

---

## UDP: Fast, Unreliable

**UDP** (User Datagram Protocol) sends packets called **datagrams** with no guarantees:
- No retransmission of lost packets.
- No ordering.
- No connection setup.

UDP is faster but less reliable. It is used for streaming, DNS, gaming, and anything where speed matters more than perfect delivery.

---

## Comparison

| Feature | TCP | UDP |
|---|---|---|
| Reliable | yes | no |
| Ordered | yes | no |
| Connection | yes | no |
| Speed | slower | faster |
| Use | HTTP, email | DNS, streaming |

---

## Where This Shows Up

Your shop server uses TCP (HTTP runs on TCP). When you request a page, TCP ensures every byte arrives in order. DNS uses UDP: a single query and response, fast and lightweight.

---

## Try It

Run `netstat -an`. Look for connections with state `ESTABLISHED` (TCP) or no state (UDP). Notice most web traffic is TCP; DNS lookups are UDP.

---

## What You Need to Understand

- TCP is reliable, ordered, connection-oriented; used by HTTP
- UDP is fast, unreliable, unordered, connectionless; used by DNS
- transport layer handles ports and end-to-end delivery
- choose TCP when correctness matters; UDP when speed matters

---

## Exercise

For each scenario, choose TCP or UDP and explain why: loading a webpage, looking up a domain name, streaming a video, sending an email.

---

## Checkpoint

Explain, in your own words:

1. What does the transport layer do?
2. What is the difference between TCP and UDP?
3. When would you use each?
