# Example: Test Network Connectivity

*`00-foundations/07-networking/examples/03-test-network-connectivity/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates testing whether hosts are reachable using `ping`.

## Concepts It Demonstrates

- [`06-how-routing-works.md`](../../concepts/06-how-routing-works.md), routing
- [`08-dns.md`](../../concepts/08-dns.md), DNS

## How to Run

```bash
ping 127.0.0.1
ping example.com
ping 192.0.2.1
```

## Sample Output

```
Reply from 127.0.0.1: bytes=32 time<1ms TTL=128
Request timed out.
```

## Try Changing

- `ping 127.0.0.1` should always succeed (loopback).
- `ping example.com` tests DNS and internet.
- `ping 192.0.2.1` (a reserved test address) should time out.
