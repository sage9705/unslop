# Tool: DNS Lookup

*`00-foundations/07-networking/tools/03-dns-lookup.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Looks up the IP address for a domain name, showing how DNS resolves names.

## The Command

```bash
nslookup <domain>
```

Examples:
```bash
nslookup example.com
nslookup example.com 8.8.8.8
```

## What to Look For

- The DNS resolver used (usually your ISP or router).
- The IP address(es) returned for the name.
- If it fails: "Non-existent domain" or "server can't find" means DNS could not resolve the name.

## Sample Output

```
Server:  UnKnown
Address:  192.168.1.1

Non-authoritative answer:
Name:    example.com
Address:  93.184.216.34
```

## Try It

1. `nslookup example.com`: note the IP address.
2. `nslookup example.com 8.8.8.8`: ask Google's DNS directly; should give the same answer.
3. `nslookup nonexistent.example.com`: should fail.

## Concepts

- [`07-domain-names.md`](../../concepts/07-domain-names.md)
- [`08-dns.md`](../../concepts/08-dns.md)
