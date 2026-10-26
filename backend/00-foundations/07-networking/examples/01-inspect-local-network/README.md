# Example: Inspect Local Network

*`00-foundations/07-networking/examples/01-inspect-local-network/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Walks through inspecting your local network: finding your IP address, listing interfaces, and checking what is listening.

## Concepts It Demonstrates

- [`03-network-interfaces.md`](../../concepts/03-network-interfaces.md), network interfaces
- [`04-ip-addresses.md`](../../concepts/04-ip-addresses.md), IP addresses
- [`09-ports-and-network-endpoints.md`](../../concepts/09-ports-and-network-endpoints.md), ports and endpoints

## How to Run

```bash
ipconfig
```
or on Linux/Mac:
```bash
ifconfig
```

Then:
```bash
netstat -an
```

## Sample Output

```
IPv4 Address. . . . . . . . . . . : 192.168.1.15

TCP    0.0.0.0:8000           0.0.0.0:0              LISTENING
```

## Try Changing

- Find your loopback address (`127.0.0.1`).
- Find your local network address (`192.168.x.x`).
- Look for your server's port in `netstat`.
