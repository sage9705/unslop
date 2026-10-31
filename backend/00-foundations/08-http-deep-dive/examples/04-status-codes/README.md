# Example: Status Codes

*`00-foundations/08-http-deep-dive/examples/04-status-codes/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that returns different status codes for different scenarios: 200, 201, 204, 400, 404, 500.

## Concepts It Demonstrates

- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md), status codes

## How to Run

```bash
python server.py
```

Then:

```bash
curl -v http://localhost:8000/200
curl -v http://localhost:8000/201
curl -v http://localhost:8000/400
curl -v http://localhost:8000/404
curl -v http://localhost:8000/500
```

## Sample Output

```
HTTP/1.1 404 Not Found
Content-Type: application/json
Content-Length: 23

{"error": "not found"}
```

## Try Changing

- Add a 301 redirect with a `Location` header.
- Add a 409 Conflict response.
- Return 401 Unauthorized for a protected endpoint without credentials.
