# HTTP Methods

*`00-foundations/06-first-server/concepts/06-http-methods.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The method tells the server what the client wants to do. What are the methods, and when do you use each?

---

## The Common Methods

| Method | Purpose | Typical Use |
|---|---|---|
| GET | Read a resource | Fetch a product, a list, a page |
| POST | Create a resource | Add a new product, place an order |
| PUT | Replace a resource | Update a product completely |
| PATCH | Partially update | Change one field of a product |
| DELETE | Remove a product | Delete a product or order |

---

## Safe and Idempotent

- **Safe methods** do not change data: GET is safe. It only reads.
- **Idempotent methods** can be repeated with the same result: GET, PUT, DELETE are idempotent. Calling DELETE twice is the same as calling it once. POST is not idempotent: calling it twice creates two resources.

---

## Where This Shows Up

The shop's catalog:
- `GET /products`: list products (safe, idempotent)
- `GET /products/1`: read one product (safe, idempotent)
- `POST /products`: add a product (not safe, not idempotent)
- `PUT /products/1`: replace a product (idempotent)
- `PATCH /products/1`: change the price (not idempotent if it increments)
- `DELETE /products/1`: remove a product (idempotent)

---

## Try It

Use `curl` with `-X` to try each method against a running server:

```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}'
curl -X PUT http://localhost:8000/products/1 -d '{"name":"Tea","price":4.50}'
curl -X DELETE http://localhost:8000/products/1
```

Notice the status codes each returns.

---

## What You Need to Understand

- GET reads; POST creates; PUT replaces; PATCH updates partially; DELETE removes
- safe methods do not change data (GET)
- idempotent methods can be repeated safely (GET, PUT, DELETE)
- POST is not idempotent

---

## Exercise

For each shop action, name the method and say whether it is safe and idempotent: view a product, add a product to the catalog, change a product's price, remove a product, place an order.

---

## Checkpoint

Explain, in your own words:

1. What does each HTTP method do?
2. What is the difference between safe and idempotent?
3. Which methods are safe? Which are idempotent?
