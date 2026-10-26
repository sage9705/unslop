# Tool: Finding Your IP Address

*`00-foundations/07-networking/tools/01-finding-your-ip-address.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows your computer's IP addresses: the private address on your local network and the loopback address.

## The Command

**Windows:**
```bash
ipconfig
```

**Linux/Mac:**
```bash
ifconfig
```
or
```bash
ip addr
```

## What to Look For

- **Loopback:** `127.0.0.1`: always present, only reachable from this machine.
- **Local network:** an address like `192.168.x.x`, `10.x.x.x`, or `172.16-31.x.x`: reachable from other machines on your Wi-Fi.
- **Public IP:** not shown by `ipconfig`; visit `https://ifconfig.me` to see it.

## Sample Output (Windows)

```
Windows IP Configuration

Ethernet adapter Ethernet:

   IPv4 Address. . . . . . . . . . . : 192.168.1.15
   Subnet Mask . . . . . . . . . . . : 255.255.255.0
   Default Gateway . . . . . . . . . : 192.168.1.1
```

## Try It

Run `ipconfig` or `ifconfig`. Write down your IPv4 address. Is it private? Visit `https://ifconfig.me` and write down your public IP. Are they different? They should be.

## Concepts

- [`03-network-interfaces.md`](../../concepts/03-network-interfaces.md)
- [`04-ip-addresses.md`](../../concepts/04-ip-addresses.md)
- [`05-private-and-public-ip.md`](../../concepts/05-private-and-public-ip.md)
