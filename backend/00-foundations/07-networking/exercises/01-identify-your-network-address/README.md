# Exercise: Identify Your Network Address

*`00-foundations/07-networking/exercises/01-identify-your-network-address/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Find your computer's IP addresses and identify which are private, public, and loopback.

## What You Need to Build

1. Run `ipconfig` (Windows) or `ifconfig`/`ip addr` (Linux/Mac).
2. List every network interface and its IP address.
3. Identify the loopback address (`127.0.0.1`).
4. Identify your private local address (`192.168.x.x`, `10.x.x.x`, or `172.16-31.x.x`).
5. Visit `https://ifconfig.me` to find your public IP address.
6. Write down all three: loopback, private, and public.

## Concepts You'll Need

- [`03-network-interfaces.md`](../../concepts/03-network-interfaces.md)
- [`04-ip-addresses.md`](../../concepts/04-ip-addresses.md)
- [`05-private-and-public-ip.md`](../../concepts/05-private-and-public-ip.md)

## Self Check

```bash
ipconfig
```
or
```bash
ifconfig
```

You should see `127.0.0.1` and an address like `192.168.x.x`.

## Verify

Run from inside the folder:

```bash
curl https://ifconfig.me
```

Your public IP should be different from your private IP.
