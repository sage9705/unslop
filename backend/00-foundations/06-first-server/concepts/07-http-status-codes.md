# HTTP Status Codes

*`00-foundations/06-first-server/concepts/07-http-status-codes.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The status code tells the client what happened. What do the codes mean?

---

## Status Code Categories

| Range | Meaning | Example |
|---|---|---|
| 1xx | Informational | (rarely used) |
| 2xx | Success | 200 OK |
| 3xx | Redirection | 301 Moved Permanently |
| 4xx | Client error | 400 Bad Request, 404 Not Found |
| 5xx | Server error | 500 Internal Server Error |

The first digit tells the category. The client looks at the category first.

---

## Common Status Codes

| Code | Name | Meaning |
|---|---|---|
| 200 | OK | The request succeeded; body has the result |
| 201 | Created | A new resource was created (after POST) |
| 204 | No Content | Success, but nothing to return (after DELETE) |
| 400 | Bad Request | The client sent invalid data |
| 404 | Not Found | The resource does not exist |
| 500 | Internal Server Error | The server crashed or failed unexpectedly |

---

## Where This Shows Up

Your shop server:
- `GET /products` → 200 with the list
- `POST /products` → 201 with the new product
- `DELETE /products/1` → 204 with no body
- `POST /products` with bad JSON → 400
- `GET /products/999` → 404 if product 999 does not exist
- A crash in your handler → 500

---

## Try It

Use `curl -v` and watch the status line in every response:

```bash
curl -v http://localhost:8000/products/1
curl -v http://localhost:8000/products/999
```

Compare the status codes: 200 versus 404.

---

## What You Need to Understand

- the status code tells the client the result
- 2xx = success, 4xx = client error, 5xx = server error
- 200 OK, 201 Created, 204 No Content, 400 Bad Request, 404 Not Found, 500 Internal Server Error
- choose the code that matches what actually happened

---

## Exercise

For each scenario, name the status code: a product is created, a product is deleted, a product is not found, bad JSON is sent, the server crashes.

---

## Checkpoint

Explain, in your own words:

1. What does a status code tell the client?
2. What is the difference between 2xx, 4xx, and 5xx?
3. When do you use 200, 201, 204, 400, 404, 500?
