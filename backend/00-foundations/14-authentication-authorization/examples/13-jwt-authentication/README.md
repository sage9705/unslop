# Example 13: JWT Authentication

*`00-foundations/14-authentication-authorization/examples/13-jwt-authentication/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Inspects the 3 Base64URL-encoded sections of a JWT (`header.payload.signature`) to show why a signed JWT's payload is readable without the secret key (and why HMAC signature verification uses `hmac.compare_digest`).

*(In real applications, always use an established JWT library such as `PyJWT` rather than rolling your own.)*

## How to Run

```bash
python jwt_demo.py
```
