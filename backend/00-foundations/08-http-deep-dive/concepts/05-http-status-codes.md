# HTTP Status Codes

*`00-foundations/08-http-deep-dive/concepts/05-http-status-codes.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

The status code tells the client what happened. What does each code mean?

---

## Status Code Categories

| Range | Meaning |
|---|---|
| 1xx | Informational (rarely used) |
| 2xx | Success |
| 3xx | Redirection |
| 4xx | Client error |
| 5xx | Server error |

The first digit tells the category. Clients look at the category first.

---

## Common Status Codes

| Code | Name | Meaning |
|---|---|---|
| 200 | OK | The request succeeded; body has the result |
| 201 | Created | A new resource was created (after POST/PUT) |
| 204 | No Content | Success, nothing to return (after DELETE) |
| 301 | Moved Permanently | The resource moved; new location in `Location` header |
| 302 | Found | Temporary redirect; new location in `Location` header |
| 400 | Bad Request | The client sent invalid data |
| 401 | Unauthorized | Authentication required |
| 403 | Forbidden | The client is authenticated but not allowed |
| 404 | Not Found | The resource does not exist |
| 409 | Conflict | The request conflicts with current state |
| 500 | Internal Server Error | The server failed unexpectedly |

---

## Choosing the Right Code

The status code tells the client how to interpret the result:
- `201` after `POST` tells the client a new resource exists and where to find it (in `Location`).
- `204` after `DELETE` tells the client the resource is gone and there is no body.
- `400` tells the client to fix its request and try again.
- `404` tells the client the resource is gone or never existed.
- `500` tells the client the server is broken; retrying might help.

---

## Where This Shows Up

Your shop server:
- `GET /products` → 200 with the list
- `POST /products` → 201 with the new product and `Location` header
- `DELETE /products/1` → 204 with no body
- `POST /products` with bad JSON → 400
- `GET /products/999` → 404
- A handler crash → 500

---

## Try It

Use `curl -v` and watch the status line in every response:

```bash
curl -v http://localhost:8000/products/1
curl -v http://localhost:8000/products/999
```

Compare 200 versus 404.

---

## What You Need to Understand

- the first digit is the category: 2xx success, 3xx redirect, 4xx client error, 5xx server error
- 200 OK, 201 Created, 204 No Content, 301/302 redirect, 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 500 Internal Server Error
- choose the code that matches what actually happened

---

## Exercise

For each scenario, name the status code: a product is created; a product is deleted; a product is not found; bad JSON is sent; the user is not logged in; the server crashes.

---

## Checkpoint

Explain, in your own words:

1. What does a status code tell the client?
2. What is the difference between 2xx, 3xx, 4xx, and 5xx?
3. When do you use 200, 201, 204, 400, 404, 500?
