# Exercise: Work with Cookies

*`00-foundations/08-http-deep-dive/exercises/08-work-with-cookies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Set a cookie with `Set-Cookie` and read it back with `Cookie`.

## What You Need to Build

Build a server that:

1. `POST /login` sets a session cookie (`Set-Cookie: session=abc123; Path=/`) and returns 200.
2. `GET /profile` reads the `Cookie` header and returns the user's profile if the cookie is present, or 401 if not.
3. `GET /logout` clears the cookie (`Set-Cookie: session=; Max-Age=0`) and returns 200.

## Concepts You'll Need

- [`11-stateless-communication.md`](../../concepts/11-stateless-communication.md)
- [`12-cookies.md`](../../concepts/12-cookies.md)

## Self Check

```bash
curl -c cookies.txt -i http://localhost:8000/login
curl -b cookies.txt -i http://localhost:8000/profile
```

First sets the cookie; second reads it and returns the profile.

## Verify

Run from inside the folder:

```bash
curl -i http://localhost:8000/profile
```

Without the cookie, returns 401.
