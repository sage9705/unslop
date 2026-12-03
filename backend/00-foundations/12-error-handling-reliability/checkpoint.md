# Error Handling & Reliability Checkpoint

*`00-foundations/12-error-handling-reliability/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, go back to the relevant file in `concepts/` and spend more time there.

The bar is simple: you should be able to explain how an application behaves under failure—expected vs. unexpected errors, propagation, transactions, cleanup, logging, timeouts, and safe retries—and implement those protections in real code.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first:

1. What is the difference between an error and an exception?
2. What is the difference between expected and unexpected failures?
3. How does an exception propagate through a program?
4. When should an exception be caught?
5. Why should errors not be silently ignored?
6. What is the difference between input validation and exception handling?
7. Why should an API return controlled error responses?
8. Why are database transactions important when an operation fails?
9. What is resource cleanup, and why does `with` help?
10. Why do applications use logs instead of returning tracebacks to clients?
11. When is retrying an operation appropriate—and when is it dangerous?
12. What is a timeout?
13. Why can retrying an operation create duplicates, and how does idempotency help?
14. What is graceful degradation?

---

## Part 2: Make an API Resilient

Take a small Task API (or start from `exercises/09-review-error-handling/bad_api.py`).

Independently:

1. **Identify every failure condition** (bad JSON, invalid fields, missing resource, SQL failure, file error, external timeout).
2. **Separate expected vs. unexpected failures** so `4xx` and `5xx` are never confused.
3. **Implement boundary error handling** returning consistent JSON error envelopes with no leaked internals.
4. **Protect multi-step database operations** with `with conn:` transactions so partial writes roll back.
5. **Ensure all resources** (files, DB connections) are released via `with` or `try...finally`.
6. **Log diagnostic context** with Python's `logging` module (`logger.exception`).
7. **Demonstrate a controlled, idempotent retry** with a timeout and attempt limit on a simulated flaky external call.
8. **Write `unittest` tests** verifying each failure case (validation `400`, missing `404`, rollback consistency, and retry behavior).

---

## Part 3: Explain Your Failure Behavior

Close your editor. Explain from memory what happens in your application when:
- A client sends invalid JSON.
- A database write fails halfway through a two-step transaction.
- An external service hangs or times out.

---

## What's Next

Now that your application handles errors safely and protects its data, you're ready for **`13-application-security`**—where you'll examine what happens when someone *deliberately* sends malicious input, tries to bypass access checks, or exploits weaknesses in your API.
