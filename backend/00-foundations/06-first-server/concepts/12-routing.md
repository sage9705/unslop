# Routing

*`00-foundations/06-first-server/concepts/12-routing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The server gets a request with a method and path. How does it decide which handler runs?

---

## What Routing Is

**Routing** is matching an incoming request (method + path) to the code that handles it. A router looks at:

1. The HTTP method: GET, POST, etc.
2. The path: `/products`, `/products/5`, `/orders`.

If both match a route, that handler runs. If nothing matches, the server returns 404 Not Found.

---

## Method + Path Together

The same path with different methods can do different things:

- `GET /products`: list all products
- `POST /products`: create a product
- `GET /products/5`: read product 5
- `PUT /products/5`: replace product 5
- `DELETE /products/5`: delete product 5

The router considers both method and path, not just the path.

---

## Parameterized Routes

Routes can include parameters: `/products/<id>`. The router matches the pattern and extracts `<id>` so the handler knows which product.

---

## Where This Shows Up

Your server's `do_GET`, `do_POST`, `do_PUT`, `do_DELETE` methods each check the path. `GET /products` runs the list handler. `POST /products` runs the create handler. Unknown paths return 404.

---

## Try It

In your server, log every request: method and path. Then send several requests and watch which handler runs for each. Confirm that `GET /products` and `POST /products` run different handlers.

---

## What You Need to Understand

- routing matches method + path to a handler
- the same path with different methods can do different things
- parameterized routes match patterns and extract values
- no match means 404 Not Found

---

## Exercise

Draw a route table for the shop server: each row has method, path pattern, and handler name. Include GET and POST on `/products`, and GET, PUT, DELETE on `/products/<id>`.

---

## Checkpoint

Explain, in your own words:

1. What is routing?
2. Why does the router consider both method and path?
3. What happens when no route matches?
