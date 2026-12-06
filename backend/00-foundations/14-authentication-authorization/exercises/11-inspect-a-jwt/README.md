# Exercise 11: Inspect a JWT

*`00-foundations/14-authentication-authorization/exercises/11-inspect-a-jwt/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Do

1. Run `examples/13-jwt-authentication/jwt_demo.py` and decode the header and payload manually with Python's `base64.urlsafe_b64decode`.
2. Modify `exp` in `examples/14-token-expiration/token_expiry.py` without re-signing and observe signature verification failing.
3. Explain why sensitive data must never be stored in a JWT payload.
