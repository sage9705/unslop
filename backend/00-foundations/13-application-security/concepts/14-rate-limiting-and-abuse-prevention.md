# Rate Limiting and Abuse Prevention

*`00-foundations/13-application-security/concepts/14-rate-limiting-and-abuse-prevention.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens if someone sends 10,000 requests per second to your login or search endpoint?

---

## Protecting Availability and Preventing Brute Force

Without **rate limiting**, a single client can:
- Brute-force passwords on `POST /login`
- Spam `POST /users` or `POST /tasks`
- Exhaust CPU and database connections with expensive queries

A **rate limiter** tracks request counts per IP or per user within a time window (e.g., max 60 requests per minute) and rejects excess requests with **`429 Too Many Requests`** (and a `Retry-After` header).

*(Note: A simple in-memory dictionary works for learning and single-process demos, but multi-instance production servers need shared storage like Redis.)*

---

## Where This Shows Up

In `examples/07-basic-rate-limiting/limiter.py`, a sliding-window counter blocks repeated requests past the threshold with `429`.

---

## Try It

Run `examples/07-basic-rate-limiting/limiter.py` and watch the 6th request in a burst get rejected with `429`.

---

## What You Need to Understand

- Rate limiting caps how many requests a client can make in a time window, returning `429 Too Many Requests`.
- In-memory limiters are great for learning/single-process apps; multi-server production apps need shared state.

---

## Checkpoint

1. What HTTP status code should a rate-limited request return?
2. Why isn't an in-memory Python dictionary enough when you run 4 copies of your API server?
