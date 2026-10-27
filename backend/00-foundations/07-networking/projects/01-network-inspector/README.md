# Project: Network Inspector

*`00-foundations/07-networking/projects/01-network-inspector/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a small command-line "network inspector" that reports what is happening on the machine's network: interfaces, addresses, listening ports, active connections, and DNS resolution for a given name.

## What You Need to Build

1. `inspect.py` that:
   - Runs `ipconfig` or `ifconfig` and parses the IP addresses.
   - Runs `netstat -an` and lists listening ports and their states.
   - Runs `nslookup` for a domain name given as an argument and shows the IP address.
   - Prints a readable report.
2. Run it and confirm the report matches what you see when running the tools directly.

## Concepts You'll Need

- [`03-network-interfaces.md`](../../concepts/03-network-interfaces.md)
- [`04-ip-addresses.md`](../../concepts/04-ip-addresses.md)
- [`08-dns.md`](../../concepts/08-dns.md)
- [`09-ports-and-network-endpoints.md`](../../concepts/09-ports-and-network-endpoints.md)

## How to Run

```bash
python inspect.py
python inspect.py example.com
```

## Verify

- The report lists your private IP address.
- The report lists at least one listening port.
- `python inspect.py example.com` shows an IP address for `example.com`.
