# Query and Path Parameters

*`00-foundations/06-first-server/concepts/11-query-and-path-parameters.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How does the client send extra data in the URL?

---

## Path Parameters

A path parameter is part of the path itself, identifying a specific resource:

```
/products/5
/orders/12
/customers/2
```

The number (`5`, `12`, `2`) identifies which resource. The server extracts it from the path. Path parameters are required: without them, the request does not make sense.

---

## Query Parameters

A query parameter comes after `?` in the URL:

```
/products?category=grains
/orders?status=open&min_total=10
/products?category=grains&max_price=20
```

Query parameters are optional. They filter, sort, or paginate results. Multiple parameters are separated by `&`.

---

## Path vs Query

| | Path Parameter | Query Parameter |
|---|---|---|
| Purpose | Identify a specific resource | Filter or modify results |
| Required | Yes | No |
| Example | `/products/5` | `/products?category=grains` |
| Parsed from | The path | The query string |

---

## Where This Shows Up

Your shop server:
- `GET /products/5`: path parameter `5` identifies one product.
- `GET /products?category=grains`: query parameter filters by category.
- `GET /products?category=grains&max_price=20`: two query parameters.

---

## Try It

Use `curl` with both:

```bash
curl http://localhost:8000/products/5
curl "http://localhost:8000/products?category=grains&max_price=20"
```

Your server parses the path parameter from the path and the query parameters from the query string.

---

## What You Need to Understand

- a path parameter is part of the path; it identifies one resource
- a query parameter comes after `?`; it filters or modifies results
- path parameters are required; query parameters are optional
- multiple query parameters use `&`

---

## Exercise

For `GET /orders/12?status=open`, identify the path parameter and the query parameter. What does each mean?

---

## Checkpoint

Explain, in your own words:

1. What is a path parameter, and what is it for?
2. What is a query parameter, and what is it for?
3. What is the difference between them?
