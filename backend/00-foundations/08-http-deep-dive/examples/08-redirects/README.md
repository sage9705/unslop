# Example: Redirects

*`00-foundations/08-http-deep-dive/examples/08-redirects/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns 301 and 302 redirects with `Location` headers.

## Concepts It Demonstrates

- [`13-redirects.md`](../../concepts/13-redirects.md), redirects

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/old-products
curl -v -L http://localhost:8000/old-products
```

## Sample Output

```
HTTP/1.1 301 Moved Permanently
Location: /products
```

With `-L`, curl follows the redirect and shows the final response.

## Try Changing

- Return 302 instead of 301 and observe the difference.
- Add a redirect chain (A → B → C) and follow it with `-L`.
- Return 307 to preserve the POST method on redirect.
