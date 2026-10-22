# Exercise: Build a Greeting Server

*`00-foundations/06-first-server/exercises/02-build-a-greeting-server/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a server that greets a user by name, using a query parameter.

## What You Need to Build

1. `GET /greet?name=Alice` returns "Hello, Alice" as plain text with status 200.
2. `GET /greet` (no name) returns "Hello, guest" with status 200.
3. Any other path returns 404.
4. Parse the `name` query parameter from `self.path`.

## Concepts You'll Need

- [`05-understanding-urls.md`](../../concepts/05-understanding-urls.md)
- [`11-query-and-path-parameters.md`](../../concepts/11-query-and-path-parameters.md)
- [`12-routing.md`](../../concepts/12-routing.md)

## Self Check

```bash
curl "http://localhost:8000/greet?name=Alice"
curl "http://localhost:8000/greet"
curl http://localhost:8000/other
```

Should return "Hello, Alice", "Hello, guest", and 404 respectively.

## Verify

Run from inside the folder:

```bash
curl -v "http://localhost:8000/greet?name=Bob"
```

Status 200, `Content-Type: text/plain`, body "Hello, Bob".
