# TCP Fundamentals

*`00-foundations/07-networking/concepts/12-tcp-fundamentals.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

TCP is reliable and ordered. How does it work?

---

## The Three-Way Handshake

Before sending data, TCP sets up a connection with a **three-way handshake**:

1. **SYN:** the client sends "I want to connect."
2. **SYN-ACK:** the server says "I agree, here is my starting sequence number."
3. **ACK:** the client says "Got it, let's send data."

Only after the handshake does data flow.

---

## Reliability

TCP numbers every byte. If a packet is lost, the receiver notices the gap and asks for it again. The sender retransmits lost packets. The receiver acknowledges each packet it gets.

---

## Ordering

TCP puts data back in order. If packet 3 arrives before packet 2, the receiver holds packet 3 until packet 2 arrives, then delivers both in order to the program.

---

## Closing a Connection

When done, both sides exchange FIN and ACK messages to close the connection gracefully. Either side can close it.

---

## Where This Shows Up

Your browser connects to the shop server with TCP. The handshake happens, then HTTP requests and responses flow, then the connection closes. Every byte is checked and ordered.

---

## Try It

Run `netstat -an` while loading a webpage. Look for connections in state `SYN_SENT`, `ESTABLISHED`, `TIME_WAIT`. Those are TCP connection states.

---

## What You Need to Understand

- TCP uses a three-way handshake to set up a connection
- TCP numbers every byte for reliability and ordering
- lost packets are retransmitted
- connections close with FIN and ACK

---

## Exercise

Draw the three-way handshake: client sends SYN, server sends SYN-ACK, client sends ACK. Label what happens at each step.

---

## Checkpoint

Explain, in your own words:

1. What is the three-way handshake?
2. How does TCP ensure reliability?
3. How does TCP ensure ordering?
