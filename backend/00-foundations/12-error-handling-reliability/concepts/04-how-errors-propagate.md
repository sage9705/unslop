# How Errors Propagate

*`00-foundations/12-error-handling-reliability/concepts/04-how-errors-propagate.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when a low-level function encounters an exception it does not handle?

---

## Bubbling Up the Call Stack

```
Route Handler       <-- catches & translates to HTTP 404/500
      ^
      |
Application Service <-- lets unexpected errors propagate (or raises domain error)
      ^
      |
Data Access         <-- lets sqlite3.Error propagate (or rolls back)
      ^
      |
Database Operation  <-- Exception occurs here!
```

When `data_access.py` raises an exception and doesn't catch it, Python **propagates** (bubbles) that exception up to `services.py`, and if `services.py` doesn't catch it, up to `routes.py`.

You do **not** need `try/except` in every function. Often, the best thing a low-level function can do is let an error propagate to a layer that actually knows how to respond to it.

---

## Where This Shows Up

In `examples/03-error-propagation/main.py`, a failure in the lowest function travels cleanly up to the top-level handler.

---

## Try It

Run `examples/03-error-propagation/main.py` and trace which function raised the exception vs. which function handled it.

---

## What You Need to Understand

- Unhandled exceptions propagate up the call stack to the nearest matching `except`.
- Low-level functions shouldn't catch errors they don't know how to handle.

---

## Checkpoint

1. What happens to an exception if no function in the call stack catches it?
2. Why is putting `try/except` around every single function usually counterproductive?
