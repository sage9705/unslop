# Exercise: Start Your First Server

*`00-foundations/06-first-server/exercises/01-start-your-first-server/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a minimal HTTP server that listens on a port and responds to a GET request.

## What You Need to Build

1. Create `server.py` using `http.server.HTTPServer` and `BaseHTTPRequestHandler`.
2. Override `do_GET` to return "Hello from the shop server" as plain text.
3. Set `Content-Type: text/plain`.
4. Run the server and confirm it listens on port 8000.
5. Use `curl` to request `http://localhost:8000/` and see the response.

## Concepts You'll Need

- [`13-how-a-server-handles-requests.md`](../../concepts/13-how-a-server-handles-requests.md)
- [`14-python-http-server.md`](../../concepts/14-python-http-server.md)
- [`08-http-headers.md`](../../concepts/08-http-headers.md)

## Self Check

```bash
curl http://localhost:8000/
```

Should print "Hello from the shop server".

## Verify

Run from inside the folder:

```bash
curl -v http://localhost:8000/
```

You should see status 200, `Content-Type: text/plain`, and the body.
