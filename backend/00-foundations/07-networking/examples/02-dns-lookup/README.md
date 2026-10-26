# Example: DNS Lookup

*`00-foundations/07-networking/examples/02-dns-lookup/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates looking up the IP address for domain names using `nslookup`.

## Concepts It Demonstrates

- [`07-domain-names.md`](../../concepts/07-domain-names.md), domain names
- [`08-dns.md`](../../concepts/08-dns.md), DNS resolution

## How to Run

```bash
nslookup example.com
nslookup example.com 8.8.8.8
nslookup nonexistent.example.com
```

## Sample Output

```
Name:    example.com
Address:  93.184.216.34
```

## Try Changing

- Look up `google.com`, `shop.example.com`, and a made-up name.
- Compare the result from your default resolver and from `8.8.8.8`.
- Confirm that a made-up name fails.
