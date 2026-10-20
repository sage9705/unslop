# Understanding URLs

*`00-foundations/06-first-server/concepts/05-understanding-urls.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A URL is more than a web address. What are its parts?

---

## URL Parts

A URL breaks down like this:

```
https://shop.example.com:8080/products/5?category=grains#section-2
```

| Part | Example | Meaning |
|---|---|---|
| Scheme | `https` | The protocol (http, https) |
| Host | `shop.example.com` | The server's domain name |
| Port | `8080` | The port on the server (default 80 for HTTP, 443 for HTTPS) |
| Path | `/products/5` | The resource on the server |
| Query | `category=grains` | Extra data after `?` |
| Fragment | `section-2` | A piece of the page (never sent to the server) |

---

## Scheme

The scheme tells the client how to talk. `http` is plain text. `https` is encrypted. Your server will use `http` for now; production uses `https`.

---

## Host and Port

The host is the server's name. The port is the door on that server. `localhost:8000` means your own machine, port 8000. A server listens on one port. Clients connect to that port.

---

## Path

The path identifies the resource: `/products`, `/orders/5`, `/customers/2/orders`. Your server routes based on the path.

---

## Query

The query sends extra data after `?`, as key=value pairs separated by `&`: `/products?category=grains&max_price=20`. Query parameters are optional and often used for filtering.

---

## Fragment

The fragment (`#section-2`) is for the browser only. It is never sent to the server. Your server never sees it.

---

## Where This Shows Up

Your server's `do_GET` method receives the path. It parses the path to find the resource. Query parameters are parsed separately for filtering. The scheme, host, port, and fragment are handled by the client and network layer.

---

## Try It

Run `curl -v "http://localhost:8000/products?category=grains"`. In the output, find the path `/products` and the query `category=grains` in the request line.

---

## What You Need to Understand

- a URL has scheme, host, port, path, query, fragment
- scheme is the protocol (http or https)
- host is the server name; port is the door
- path identifies the resource; query sends extra data
- fragment is never sent to the server

---

## Exercise

Break down `https://api.shop.com:443/orders/5?status=open#top` into each part. Which part does your server see? Which part does it not see?

---

## Checkpoint

Explain, in your own words:

1. What are the six parts of a URL?
2. What is the difference between path and query?
3. Why does the server never see the fragment?
