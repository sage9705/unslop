# Debugging: Incorrect HTTP Method

*`00-foundations/08-http-deep-dive/debugging/01-incorrect-http-method/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to create a product with `GET /products` and nothing happened. Or I tried to read with `POST /products` and got an error."

## Reproduce It

```bash
curl -X GET http://localhost:8000/products -d '{"name":"Tea"}'
```

or

```bash
curl -X POST http://localhost:8000/products/1
```

## Investigate

1. Check the method the client used. `GET` reads; it does not create. A body on a `GET` is unusual and often ignored.
2. Check the method the server expects for that path. `POST /products` creates; `GET /products` lists.
3. Check whether the server returns 405 Method Not Allowed for the wrong method.

## Fix It

1. Use the correct method: `POST` to create, `GET` to read, `PUT` to replace, `PATCH` to update, `DELETE` to remove.
2. If the server should reject wrong methods, return 405 Method Not Allowed with an `Allow` header listing valid methods.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`GET` is for reading. It should not have a body and should not change state. Use `POST` for creating.

</details>

## Self Check

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Returns 201, not 405 or 400.
