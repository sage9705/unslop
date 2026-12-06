# Example 14: Token Expiration

*`00-foundations/14-authentication-authorization/examples/14-token-expiration/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Verifies JWT signature, allowed algorithm (`HS256` only), and `exp` expiration claim, rejecting expired or tampered tokens.

## How to Run

```bash
python token_expiry.py
```
