# Timeouts

*`00-foundations/12-error-handling-reliability/concepts/13-timeouts.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens if your server calls an external API—and that external API hangs and never sends a response?

---

## Why Waiting Forever Breaks Your Server

Without a timeout, `urllib.request.urlopen(url)` can block indefinitely. If 20 users trigger that endpoint, all 20 server handlers freeze waiting on a dead connection, and your whole API stops responding.

A **timeout** sets a hard limit on how long your code will wait:

```python
import urllib.request

with urllib.request.urlopen("https://api.example.com/status", timeout=3.0) as resp:
    data = resp.read()
```

If the external service doesn't respond within 3 seconds, Python raises `TimeoutError` (`socket.timeout`), freeing the handler so your app can log the failure, retry safely if appropriate, or return a clean `503`/`504` response.

---

## Where This Shows Up

In `exercises/08-handle-temporary-failures/`, you combine a timeout with a bounded retry loop.

---

## Try It

Think about what happens if your timeout is 10 seconds and you retry 5 times: the user waits 50 seconds! Keep timeouts and retry counts small together.

---

## What You Need to Understand

- Always set explicit timeouts on external network calls and database locks.
- A timeout turns an indefinite hang into a catchable exception.

---

## Checkpoint

1. What happens to a server if it makes external HTTP calls without a timeout?
2. Why should you consider total wait time (`timeout * max_attempts`) when combining timeouts and retries?
