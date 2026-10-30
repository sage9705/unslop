# Redirects

*`00-foundations/08-http-deep-dive/concepts/13-redirects.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A resource moved. How does the server tell the client where it went?

---

## What a Redirect Is

A **redirect** is a response that tells the client the resource is at a different URL. The response has a 3xx status code and a `Location` header with the new URL. The client automatically makes a new request to that URL.

---

## Common Redirect Codes

| Code | Meaning | Permanent? |
|---|---|---|
| 301 | Moved Permanently | Yes |
| 302 | Found | No (temporary) |
| 307 | Temporary Redirect | No (preserves method) |
| 308 | Permanent Redirect | Yes (preserves method) |

---

## 301 vs 302

- **301 Moved Permanently:** the resource is gone forever at the old URL. Clients and caches should use the new URL from now on.
- **302 Found:** the resource is temporarily at the new URL. Clients should keep using the old URL.

---

## Where This Shows Up

Your shop moved `/old-products` to `/products`. The server returns `301 Moved Permanently` with `Location: /products`. The browser follows the redirect and shows the new page.

---

## Try It

Use `curl -v` to follow a redirect:

```bash
curl -v http://localhost:8000/old-products
```

Watch for `301` or `302` and the `Location` header. Use `-L` to follow the redirect automatically.

---

## What You Need to Understand

- a redirect is a 3xx response with a `Location` header
- 301 is permanent; 302 is temporary
- 307 and 308 preserve the request method
- clients follow redirects automatically

---

## Exercise

Write the response for redirecting `/old-products` to `/products` permanently: status line, `Location` header, and any body.

---

## Checkpoint

Explain, in your own words:

1. What is a redirect?
2. What is the difference between 301 and 302?
3. What header carries the new URL?
