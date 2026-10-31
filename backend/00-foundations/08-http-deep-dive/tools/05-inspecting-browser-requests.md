# Tool: Inspecting Browser Requests

*`00-foundations/08-http-deep-dive/tools/05-inspecting-browser-requests.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows how to inspect real HTTP requests and responses from a browser using developer tools.

## The Steps

1. Open your browser's developer tools (F12 or right-click → Inspect).
2. Go to the Network tab.
3. Reload the page or trigger an action (submit a form, click a button).
4. Click a request in the list to see its details.

## What to Look For

- **Request:** method, URL, status code, request headers, request body.
- **Response:** status code, response headers, response body, timing.
- **Headers tab:** all request and response headers.
- **Response tab:** the body as text or JSON.
- **Timing:** how long each phase took (DNS, connect, send, wait, receive).

## Sample Output

A request to `https://shop.example.com/products`:
- Method: GET
- Status: 200 OK
- Request headers: `Accept: application/json`, `User-Agent`, `Referer`
- Response headers: `Content-Type: application/json`, `Cache-Control: max-age=60`, `ETag: "v1"`
- Response body: JSON array of products

## Try It

1. Open your shop server in the browser: `http://localhost:8000/products`.
2. Open the Network tab and reload.
3. Click the `/products` request.
4. Check the request headers, response headers, and response body.
5. Try `http://localhost:8000/products/999` and confirm a 404.

## Concepts

- [`01-revisiting-http.md`](../../concepts/01-revisiting-http.md)
- [`04-http-methods-and-semantics.md`](../../concepts/04-http-methods-and-semantics.md)
- [`05-http-status-codes.md`](../../concepts/05-http-status-codes.md)
- [`06-http-headers.md`](../../concepts/06-http-headers.md)
- [`14-http-caching.md`](../../concepts/14-http-caching.md)
