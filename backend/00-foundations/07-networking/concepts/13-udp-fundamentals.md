# UDP Fundamentals

*`00-foundations/07-networking/concepts/13-udp-fundamentals.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

UDP is fast and unreliable. How does it work, and when do you use it?

---

## What UDP Does

**UDP** (User Datagram Protocol) sends **datagrams**: independent packets from one program to another. There is no connection setup, no acknowledgments, no retransmission, no ordering. You send a datagram, and hope it arrives.

---

## No Handshake

Unlike TCP, UDP does not do a three-way handshake. The sender just sends. The receiver just receives. There is no concept of an open connection.

---

## Unreliable

If a UDP datagram is lost, no one knows. If datagrams arrive out of order, no one reorders them. If a datagram is corrupted, it may be dropped. The application must handle all of that itself, or accept the loss.

---

## Fast

Because there is no handshake, no acknowledgments, and no retransmission, UDP is fast. It is ideal for small, quick exchanges and for streaming where losing one frame is better than waiting for a retry.

---

## Where This Shows Up

DNS uses UDP: one query, one response, fast. If the response is lost, the client just asks again. Video streaming uses UDP: losing one frame is better than pausing to retransmit.

---

## Try It

Run `netstat -an` and look for UDP entries. DNS queries to port 53 are UDP. Compare to TCP connections to port 443.

---

## What You Need to Understand

- UDP sends datagrams with no guarantees
- no handshake, no acknowledgments, no retransmission, no ordering
- UDP is fast but unreliable
- used for DNS, streaming, gaming

---

## Exercise

For a DNS lookup, is TCP or UDP better? Why? For loading a webpage, is TCP or UDP better? Why?

---

## Checkpoint

Explain, in your own words:

1. What is a UDP datagram?
2. What guarantees does UDP not provide?
3. When is UDP better than TCP?
