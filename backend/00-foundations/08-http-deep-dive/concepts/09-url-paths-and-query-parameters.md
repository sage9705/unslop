# URL Paths and Query Parameters

*`00-foundations/08-http-deep-dive/concepts/09-url-paths-and-query-parameters.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The request line has a path. What is the path, and what are query parameters?

---

## The URL Path

The path identifies the resource: `/products`, `/products/5`, `/orders/12/items`. It comes after the host and before the query string. The server routes based on the path.

---

## Query Parameters

Query parameters come after `?` in the URL: `/products?category=grains&max_price=20`. They are key-value pairs separated by `&`. They filter, sort, paginate, or otherwise modify the request.

---

## Path vs Query

| | Path | Query |
|---|---|---|
| Purpose | Identify a specific resource | Filter or modify results |
| Required | Yes | No |
| Example | `/products/5` | `/products?category=grains` |
| Semantics | The resource itself | A view or filter of resources |

---

## Where This Shows Up

Your shop API:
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

Your server parses the path from the path and query parameters from the query string.

---

## What You Need to Understand

- the path identifies the resource
- query parameters come after `?` and filter or modify results
- path identifies the resource; query modifies the view
- multiple query parameters use `&`

---

## Exercise

For `GET /orders/12?status=open&min_total=50`, identify the path, the path parameter, and the query parameters. What does each mean?

---

## Checkpoint

Explain, in your own words:

1. What is the URL path?
2. What are query parameters?
3. What is the difference between path and query?
