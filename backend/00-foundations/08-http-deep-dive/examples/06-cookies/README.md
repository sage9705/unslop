# Example: Cookies

*`00-foundations/08-http-deep-dive/examples/06-cookies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A server that sets a session cookie with `Set-Cookie` and reads it back with `Cookie` on subsequent requests.

## Concepts It Demonstrates

- [`11-stateless-communication.md`](../../concepts/11-stateless-communication.md), statelessness
- [`12-cookies.md`](../../concepts/12-cookies.md), cookies

## How to Run

```bash
python server.py
```

Then:

```bash
curl -c cookies.txt -i http://localhost:8000/login
curl -b cookies.txt -i http://localhost:8000/profile
```

## Sample Output

Response to `/login`:
```
Set-Cookie: session=abc123; Path=/
```

Request to `/profile`:
```
Cookie: session=abc123
```

## Try Changing

- Add `HttpOnly` and `Secure` attributes to the cookie.
- Add a `Max-Age` attribute.
- Read the cookie and return the user's profile.
