# Hello Server

*`00-foundations/06-first-server/examples/01-hello-server/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A minimal HTTP server that listens on port 8000 and returns "Hello, world" for any GET request. The first step: getting a server to run and answer.

## Concepts It Demonstrates

- [`01-why-programs-communicate.md`](../../concepts/01-why-programs-communicate.md)
- [`02-client-and-server.md`](../../concepts/02-client-and-server.md)
- [`03-what-is-http.md`](../../concepts/03-what-is-http.md)
- [`13-how-a-server-handles-requests.md`](../../concepts/13-how-a-server-handles-requests.md)
- [`14-python-http-server.md`](../../concepts/14-python-http-server.md)

## How to Run

```bash
python server.py
```

Then in another terminal:

```bash
curl http://localhost:8000/
```

## Sample Output

```
Serving on port 8000
```

And from curl:

```
Hello, world
```

## Try Changing

- Change the response body to something else.
- Change the port to 9000.
- Add a `Content-Type: text/plain` header.
