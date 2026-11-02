# Debugging: Wrong Status Code

*`00-foundations/08-http-deep-dive/debugging/02-wrong-status-code/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I created a product but got 200 instead of 201. Or I deleted something and got 200 with a body instead of 204."

## Reproduce It

```bash
curl -v -X POST http://localhost:8000/products -d '{"name":"Tea","price":4.00}' -H "Content-Type: application/json"
```

Check the status line: `200 OK` instead of `201 Created`.

## Investigate

1. Check your `send_response` calls. Are you using the right code for each action?
2. POST create should be 201. PUT update should be 200. DELETE should be 204. GET should be 200.
3. 204 must have no body. Do not write to `wfile` after a 204.

## Fix It

1. Change `send_response(200)` to `send_response(201)` for POST creates.
2. Change DELETE to `send_response(204)` and skip `wfile.write`.
3. Confirm with `curl -v` that the status line matches.

<details>
<summary>Hint, if you're genuinely stuck</summary>

For 204: call `send_response(204)`, send headers, call `end_headers()`, and do not write to `wfile`.

</details>

## Self Check

```bash
curl -v -X DELETE http://localhost:8000/products/1
```

Status line should be `204 No Content` and there should be no body.
