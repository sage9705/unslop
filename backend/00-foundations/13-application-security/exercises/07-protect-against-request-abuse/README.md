# Exercise 07: Protect Against Request Abuse

*`00-foundations/13-application-security/exercises/07-protect-against-request-abuse/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

An endpoint has no request limit, allowing a client to send thousands of requests in a loop.

## What You Need to Build

1. Integrate a `RateLimiter(max_requests=5, window_seconds=10)` into a local HTTP server handler.
2. Return `429 Too Many Requests` with `Retry-After` header and `{"error": {"code": "RATE_LIMITED", ...}}` once the limit is exceeded.
3. Write a test sending 7 rapid requests and asserting requests 1–5 succeed and requests 6–7 return `429`.
