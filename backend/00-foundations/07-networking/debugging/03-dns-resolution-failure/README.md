# Debugging: DNS Resolution Failure

*`00-foundations/07-networking/debugging/03-dns-resolution-failure/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to visit `shop.example.com` and got 'server not found' or 'unknown host.'"

## Reproduce It

```bash
nslookup shop.example.com
```

Error: "Non-existent domain" or "server can't find shop.example.com."

## Investigate

1. Is the domain name spelled correctly? A typo means no DNS record.
2. Does the domain exist at all? Try a known domain like `example.com`. If that works, DNS is fine; the specific name does not exist.
3. Is your DNS resolver working? Try `nslookup shop.example.com 8.8.8.8`. If Google's DNS works but yours does not, your resolver is the problem.
4. Can you reach the server by IP directly? If you know the server's IP, `ping` it or `curl` it. If that works, only DNS is broken.

## Fix It

1. Correct the domain name spelling.
2. Register or create the DNS record for the name.
3. Or use a different DNS resolver.
4. Use the IP address directly as a workaround.

<details>
<summary>Hint, if you're genuinely stuck</summary>

If `nslookup example.com` works but `nslookup shop.example.com` does not, DNS is fine; the name simply does not have a record.

</details>

## Self Check

```bash
nslookup example.com
nslookup shop.example.com
```

`example.com` resolves. `shop.example.com` fails until you add the record.
