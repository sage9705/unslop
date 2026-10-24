# First Server Checkpoint

*`00-foundations/06-first-server/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that's useful information. Go back to the relevant file in `concepts/` and spend more time there.

The bar is simple: you should be able to sit down with a Python HTTP server, handle GET and POST requests, return JSON, route by path and method, read request bodies, and explain what is happening at each step without reading it off the screen.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first. If you get stuck on one, that tells you exactly where to go back and review.

1. What is the difference between a client and a server?
2. What is HTTP, and what does it do?
3. What are the parts of an HTTP request: method, path, headers, body?
4. What are the parts of an HTTP response: status code, headers, body?
5. What is a URL made of: scheme, host, port, path, query?
6. What is the difference between GET and POST? When do you use each?
7. What do status codes 200, 201, 204, 400, 404, and 500 mean?
8. What are HTTP headers, and what are two common ones?
9. What is a request body, and when is it used?
10. What is JSON over HTTP, and why is it common?
11. What is the difference between a query parameter and a path parameter?
12. What is routing, and how does a server decide which handler to run?

---

## Part 2: Build Something New

Every exercise so far has described its steps in detail. This one leaves the design to you.

**The problem:** Build a small HTTP server for the shop's catalog. The real deliverable is a working server with clear routes, correct status codes, and JSON responses.

### Setup

1. Make a new empty folder anywhere, for example `catalog-server/`.
2. Create `server.py` using Python's `http.server` module.
3. Keep product data in memory (a list of dictionaries) for now.

### What the server must do

Work through it the way the rest of Unslop has taught you:

- **Start the server.** Run it and confirm it listens on a port (e.g. 8000).
- **GET /products.** Return all products as JSON with status 200.
- **GET /products/<id>.** Return one product as JSON with status 200, or 404 if not found.
- **POST /products.** Read the request body as JSON, add a new product, return it with status 201.
- **PUT /products/<id>.** Read the request body as JSON, update the product, return it with status 200, or 404 if not found.
- **DELETE /products/<id>.** Remove the product, return status 204, or 404 if not found.
- **Route by method and path.** The same path with different methods does different things.
- **Return correct headers.** `Content-Type: application/json` on JSON responses.
- **Handle bad requests.** Malformed JSON gets status 400. Unknown paths get 404.

### Then break it on purpose

Send a POST with malformed JSON. Confirm you get 400. Request a product that does not exist. Confirm you get 404. Send a GET to an unknown path. Confirm you get 404.

### Verify your work

From inside your folder:

- Start the server in one terminal.
- Use `curl` in another to test each endpoint.
- Confirm each endpoint returns the expected status code and body.
- `curl -v` should show the correct headers and status codes.

---

## Part 3: The Final Question

Close the file. Do not look at your server or your terminal.

Can you explain, from memory, what an HTTP request is, what an HTTP response is, how routing works, what status codes mean, and how you handled each method?

If yes, you are ready to move on. If not, that's useful information. Go back to the part that felt uncertain:`concepts/03-what-is-http.md`, `concepts/06-http-methods.md`, `concepts/07-http-status-codes.md`, `concepts/12-routing.md`, or `concepts/14-python-http-server.md`. Return when it feels solid.

---

## What's Next

Once this genuinely feels solid, move on to the next module in the Foundations path. HTTP servers let your programs talk to the world. Everything you build after this can be a server that other programs call.

Everything you just practiced, handling requests and responses, returning JSON, routing by path and method, reading bodies, using status codes, is the same skill you will use on real projects: a solo script or a production API, the scale changes, the conversation stays the same.
