# Tool: Testing Connectivity

*`00-foundations/07-networking/tools/02-testing-connectivity.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Tests whether a host is reachable and how long packets take to come back, using `ping`.

## The Command

```bash
ping <host>
```

Examples:
```bash
ping 127.0.0.1
ping 192.168.1.1
ping example.com
```

## What to Look For

- **Reply received:** the host is reachable. Each line shows the time in milliseconds.
- **Request timed out:** the host did not respond. It may be down, unreachable, or blocking ping.
- **Unknown host:** DNS could not resolve the name.

## Sample Output

```
Pinging example.com [93.184.216.34] with 32 bytes of data:
Reply from 93.184.216.34: bytes=32 time=24ms TTL=55
Reply from 93.184.216.34: bytes=32 time=26ms TTL=55

Ping statistics for 93.184.216.34:
    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),
```

## Try It

1. `ping 127.0.0.1`: should always succeed (loopback).
2. `ping example.com`: tests DNS and internet connectivity.
3. `ping 192.0.2.1`: a reserved test address; should time out.

## Concepts

- [`06-how-routing-works.md`](../../concepts/06-how-routing-works.md)
- [`08-dns.md`](../../concepts/08-dns.md)
