# Exercise: Choose the Correct HTTP Method

*`00-foundations/08-http-deep-dive/exercises/02-choose-the-correct-http-method/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

For each shop action, choose the correct HTTP method and explain why.

## What You Need to Build

Write down the method for each action:

1. View the list of products.
2. View one product.
3. Add a new product.
4. Replace a product entirely.
5. Change only a product's price.
6. Remove a product.
7. Place an order.

Then build a server that implements each with the correct method and returns the correct status code.

## Concepts You'll Need

- [`04-http-methods-and-semantics.md`](../../concepts/04-http-methods-and-semantics.md)
- [`10-safe-and-idempotent-methods.md`](../../concepts/10-safe-and-idempotent-methods.md)

## Self Check

```bash
curl -X GET http://localhost:8000/products
curl -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

GET returns 200; POST returns 201.

## Verify

Run from inside the folder:

```bash
curl -X DELETE http://localhost:8000/products/1
```

Returns 204 No Content.
