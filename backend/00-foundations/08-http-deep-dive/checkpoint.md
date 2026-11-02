# HTTP Deep Dive Checkpoint

*`00-foundations/08-http-deep-dive/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that's useful information. Go back to the relevant file in `concepts/` or `tools/` and spend more time there.

The bar is simple: you should be able to explain HTTP message structure, choose methods and status codes deliberately, use headers correctly, handle cookies and redirects, implement caching, and trace a complete request lifecycle without reading it off the screen.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first. If you get stuck on one, that tells you exactly where to go back and review.

1. What are the parts of an HTTP request? Of an HTTP response?
2. What is the request line, and what three parts does it have?
3. What is the difference between GET and POST? Between PUT and PATCH?
4. What does it mean for a method to be safe? To be idempotent?
5. Which methods are safe? Which are idempotent?
6. What do status codes 200, 201, 204, 301, 302, 400, 401, 403, 404, 409, 500 mean?
7. What are HTTP headers, and what are three common request headers and three common response headers?
8. What is `Content-Type`, and why does it matter?
9. What is the difference between a URL path and a query parameter?
10. What does it mean that HTTP is stateless?
11. How do cookies add state to a stateless protocol?
12. What is the difference between a 301 and a 302 redirect?
13. What does `Cache-Control` do? What is an `ETag`?
14. What is content negotiation, and how do `Accept` and `Content-Type` work?
15. What is the difference between HTTP/1.1 and HTTP/2 connection behavior?
16. Trace a complete HTTP request from the client opening a connection to the response being fully received.

---

## Part 2: Build Something New

Every exercise so far has described its steps in detail. This one leaves the design to you.

**The problem:** Build a well-behaved HTTP API for the shop's catalog. The real deliverable is correct HTTP: right methods, right status codes, right headers, cookies where needed, caching where appropriate.

### Setup

1. Make a new empty folder anywhere, for example `catalog-api/`.
2. Create `server.py` using Python's `http.server` module.
3. Keep product data in memory (a list of dictionaries).

### What the API must do

Work through it the way the rest of Unslop has taught you:

- **GET /products**: return all products as JSON, status 200, `Content-Type: application/json`.
- **GET /products/<id>**: return one product as JSON, status 200, or 404 if not found.
- **POST /products**: read JSON body, validate, create product, return it with status 201 and `Location` header.
- **PUT /products/<id>**: read JSON body, replace the product, return it with status 200, or 404.
- **PATCH /products/<id>**: read JSON body, update only the fields provided, return it with status 200, or 404.
- **DELETE /products/<id>**: remove the product, return status 204 with no body, or 404.
- **Use correct status codes.** 200 for success, 201 for created, 204 for deleted, 400 for bad input, 404 for not found, 409 for conflict.
- **Use correct headers.** `Content-Type: application/json` on JSON responses. `Cache-Control` on GET responses. `Set-Cookie` if you implement a session.
- **Implement caching.** GET responses should include `Cache-Control` and optionally `ETag`. Clients should not re-fetch unchanged data.
- **Handle bad input.** Malformed JSON returns 400. Missing fields return 400.
- **Use correct methods.** GET for reading, POST for creating, PUT for replacing, PATCH for partial updates, DELETE for removing.

### Then break it on purpose

Send a POST with malformed JSON. Confirm 400. Request a product that does not exist. Confirm 404. Send a PUT to create (should be 409 or 400). Confirm correct behavior.

### Verify your work

From inside your folder:

- Start the server in one terminal.
- Use `curl -v` to test each endpoint.
- Confirm each endpoint returns the expected status code, headers, and body.
- Confirm `GET /products` includes `Cache-Control`.

---

## Part 3: The Final Question

Close the file. Do not look at your server or your terminal.

Can you explain, from memory, what makes an HTTP server well-behaved: the right method, the right status code, the right headers, safe and idempotent methods, cookies, redirects, caching, and the complete lifecycle?

If yes, you are ready to move on. If not, that's useful information. Go back to the part that felt uncertain:`concepts/04-http-methods-and-semantics.md`, `concepts/05-http-status-codes.md`, `concepts/06-http-headers.md`, `concepts/10-safe-and-idempotent-methods.md`, `concepts/12-cookies.md`, `concepts/13-redirects.md`, `concepts/14-http-caching.md`, or `concepts/17-the-complete-http-lifecycle.md`. Return when it feels solid.

---

## What's Next

Once this genuinely feels solid, move on to the next module in the Foundations path. HTTP is the language of the web. Everything you build after this speaks it properly.

Everything you just practiced, message structure, methods and semantics, status codes, headers, bodies, content types, cookies, redirects, caching, content negotiation, connection behavior, and the complete lifecycle, is the same skill you will use on real projects: a solo script or a production API, the scale changes, the protocol stays the same.
