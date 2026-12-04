# Example 07: Basic Rate Limiting

*`00-foundations/13-application-security/examples/07-basic-rate-limiting/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates an in-memory sliding-window rate limiter that allows up to N requests per window per client key and returns `False` (`429 Too Many Requests`) when exceeded.

## How to Run

```bash
python limiter.py
```
