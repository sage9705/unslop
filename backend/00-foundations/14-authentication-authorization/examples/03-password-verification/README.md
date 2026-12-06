# Example 03: Password Verification

*`00-foundations/14-authentication-authorization/examples/03-password-verification/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Verifies a candidate password against a stored `salt$hash` string using `hmac.compare_digest` for constant-time comparison.

## How to Run

```bash
python verify.py
```
