# Exercise: Investigate Domain Resolution

*`00-foundations/07-networking/exercises/03-investigate-domain-resolution/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Use `nslookup` to resolve domain names and understand how DNS works.

## What You Need to Build

1. Run `nslookup example.com` and write down the IP address.
2. Run `nslookup example.com 8.8.8.8` and confirm the same answer.
3. Run `nslookup nonexistent.example.com` and confirm it fails.
4. Run `nslookup google.com` and write down its IP.
5. `ping` each IP address and confirm it responds.

## Concepts You'll Need

- [`07-domain-names.md`](../../concepts/07-domain-names.md)
- [`08-dns.md`](../../concepts/08-dns.md)

## Self Check

```bash
nslookup example.com
```

Should return an IP address for `example.com`.

## Verify

Run from inside the folder:

```bash
nslookup nonexistent.example.com
```

Should fail with "Non-existent domain" or similar.
