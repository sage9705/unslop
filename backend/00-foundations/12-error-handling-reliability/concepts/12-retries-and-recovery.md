# Retries and Recovery

*`00-foundations/12-error-handling-reliability/concepts/12-retries-and-recovery.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When calling an external service fails once, should you give up immediately or try again?

---

## Transient vs. Permanent Failures

- **Transient (temporary) failure:** Network blip, brief `503 Service Unavailable`, temporary lock. Trying again a moment later may succeed.
- **Permanent failure:** `400 Bad Request` (invalid input), `404 Not Found`, wrong API key. Retrying 100 times will fail 100 times.

---

## Bounded Retries with Delay

When retrying a transient failure, always set:
1. **A retry limit** (e.g., `max_attempts = 3`)—never retry in an infinite `while True` loop.
2. **A brief delay** between attempts (e.g., `0.2s`, `0.4s`) so you don't hammer a struggling service.

```python
for attempt in range(1, max_attempts + 1):
    try:
        return call_external_service()
    except TemporaryServiceError:
        if attempt == max_attempts:
            raise
        time.sleep(0.2 * attempt)
```

---

## Where This Shows Up

In `examples/08-retry-a-failed-operation/main.py`, a simulated flaky service fails twice and succeeds on attempt 3—and if it fails all 3 times, the error propagates cleanly.

---

## Try It

Run `examples/08-retry-a-failed-operation/main.py` and observe the attempt log.

---

## What You Need to Understand

- Retry only transient failures, never permanent `4xx` errors.
- Always enforce a maximum attempt limit and a delay between retries.

---

## Checkpoint

1. Why is retrying a `400 Bad Request` pointless?
2. Why is an unbounded `while True` retry loop dangerous?
