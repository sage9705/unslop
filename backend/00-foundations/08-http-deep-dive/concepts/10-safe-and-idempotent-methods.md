# Safe and Idempotent Methods

*`00-foundations/08-http-deep-dive/concepts/10-safe-and-idempotent-methods.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Some methods are safe to repeat. Some are not. What does that mean?

---

## Safe Methods

A **safe** method does not change server state. It only reads. `GET` and `HEAD` are safe. Calling `GET /products` ten times does not change anything. Safe methods can be cached, prefetched, and bookmarked without side effects.

---

## Idempotent Methods

An **idempotent** method can be repeated with the same result. `GET`, `HEAD`, `PUT`, and `DELETE` are idempotent. Calling `DELETE /products/5` twice is the same as calling it once: the product is gone after the first call; the second call finds nothing (or returns 404). `POST` is not idempotent: calling it twice creates two resources.

---

## Comparison

| Method | Safe? | Idempotent? |
|---|---|---|
| GET | Yes | Yes |
| HEAD | Yes | Yes |
| PUT | No | Yes |
| PATCH | No | No (usually) |
| POST | No | No |
| DELETE | No | Yes |

---

## Why It Matters

Clients and intermediaries rely on these properties:
- Browsers may retry idempotent requests automatically if they fail.
- Caches may store safe responses.
- Proxies may replay idempotent requests.
- Using `POST` for an action that should be idempotent means retries create duplicates.

---

## Where This Shows Up

Your shop API:
- `GET /products`: safe and idempotent; cacheable.
- `POST /products`: not safe, not idempotent; retrying creates duplicate products.
- `PUT /products/5`: idempotent; retrying replaces the same product.
- `DELETE /products/5`: idempotent; retrying removes the same product.

---

## Try It

Send `POST /products` twice with the same data. Confirm two products are created. Send `PUT /products/1` twice with the same data. Confirm one product is updated (not duplicated).

---

## What You Need to Understand

- safe methods do not change server state (GET, HEAD)
- idempotent methods can be repeated with the same result (GET, HEAD, PUT, DELETE)
- POST is not idempotent
- clients and intermediaries rely on these properties

---

## Exercise

For each shop action, name the method and say whether it is safe and idempotent: view a product, add a product, replace a product, change a product's price, remove a product, place an order.

---

## Checkpoint

Explain, in your own words:

1. What is a safe method?
2. What is an idempotent method?
3. Which methods are safe? Which are idempotent?
