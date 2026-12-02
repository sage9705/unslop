# Graceful Degradation

*`00-foundations/12-error-handling-reliability/concepts/16-graceful-degradation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If a secondary feature stops working, does the entire application have to go down with it?

---

## Essential vs. Optional Functionality

Imagine a Task Dashboard endpoint `GET /dashboard` that returns:
1. **Essential:** The user's saved tasks from SQLite.
2. **Optional:** An external "tip of the day" or recommendation feed.

If the external tip service times out, returning `500` for the whole dashboard blocks the user from seeing their own tasks.

With **graceful degradation**, you:
- Keep the essential part working (return the user's tasks).
- Fall back safely for the optional part (e.g., `"tip": null` or `"recommendations_available": false`), and log a `WARNING` for developers.
- Communicate any limitation clearly rather than silently pretending the missing data is complete.

---

## Where This Shows Up

In `projects/01-resilient-task-api/`, if a simulated notification or external metadata service is unavailable, core task operations still succeed safely.

---

## Try It

Think of an app you use daily (like an e-commerce site or music app). What secondary feature could fail while the core app still works?

---

## What You Need to Understand

- Separate essential functionality from optional functionality.
- Graceful degradation preserves core features when an optional dependency fails.
- Always log the partial failure and communicate limitations honestly.

---

## Checkpoint

1. What is graceful degradation?
2. Why shouldn't an optional feature's failure take down an essential endpoint?
