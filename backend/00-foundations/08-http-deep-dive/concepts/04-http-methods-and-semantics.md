# HTTP Methods and Semantics

*`00-foundations/08-http-deep-dive/concepts/04-http-methods-and-semantics.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Each HTTP method has a meaning. What does each method mean, and when should you use it?

---

## The Standard Methods

| Method | Meaning | Typical Use | Has Body? |
|---|---|---|---|
| GET | Read a resource | Fetch a product or list | No |
| POST | Create a resource | Add a product, place an order | Yes |
| PUT | Replace a resource | Replace a product entirely | Yes |
| PATCH | Partially update | Change one field of a product | Yes |
| DELETE | Remove a resource | Delete a product or order | No |

---

## Semantics Matter

Using the wrong method breaks the web's conventions:
- Using `POST` to read data prevents caching and bookmarking.
- Using `GET` to create data can be triggered by a link click or prefetch, creating data accidentally.
- Using `PUT` when you mean `PATCH` replaces the whole resource instead of one field.

Clients, caches, and intermediaries all rely on method semantics.

---

## Where This Shows Up

Your shop API:
- `GET /products`: read the catalog (safe, cacheable)
- `POST /products`: add a new product (creates data)
- `PUT /products/5`: replace product 5 entirely
- `PATCH /products/5`: change only the price of product 5
- `DELETE /products/5`: remove product 5

---

## Try It

Use `curl` with `-X` to try each method:

```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}'
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}'
curl -X PATCH http://localhost:8000/products/1 -d '{"price":4.50}'
curl -X DELETE http://localhost:8000/products/1
```

Notice the status codes each returns.

---

## What You Need to Understand

- GET reads; POST creates; PUT replaces; PATCH partially updates; DELETE removes
- each method has a defined semantics
- using the wrong method breaks caching, bookmarks, and client expectations
- POST, PUT, PATCH typically have a body; GET and DELETE typically do not

---

## Exercise

For each shop action, name the method and explain why: view a product, add a product, replace a product entirely, change a product's price only, remove a product, place an order.

---

## Checkpoint

Explain, in your own words:

1. What does each HTTP method mean?
2. Why do method semantics matter?
3. Which methods typically have a body? Which do not?
