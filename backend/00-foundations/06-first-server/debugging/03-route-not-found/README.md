# Debugging: Route Not Found

*`00-foundations/06-first-server/debugging/03-route-not-found/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I requested `/products` but got 404 Not Found. I know I wrote that route."

## Reproduce It

```bash
curl -v http://localhost:8000/products
```

Response: `404 Not Found`.

## Investigate

1. Check the path in your handler: is it exactly `/products`? A typo like `/product` or `/products/` (trailing slash) does not match.
2. Check the method: is `do_GET` defined? `GET /products` goes to `do_GET`, not `do_POST`.
3. Check that the server was restarted after you edited the code. `serve_forever()` does not reload changes.

## Fix It

1. Match the path exactly, including trailing slashes.
2. Define the right `do_*` method for the HTTP method.
3. Stop and restart the server after editing.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Log `self.command` and `self.path` on every request to see exactly what the server receives. Then compare to your route conditions.

</details>

## Self Check

```bash
curl -v http://localhost:8000/products
```

Should return 200, not 404.
