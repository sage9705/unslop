# Safe Retries and Idempotency

*`00-foundations/12-error-handling-reliability/concepts/14-safe-retries-and-idempotency.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

If a request times out after you sent it, is it always safe to retry it?

---

## The Duplicate Operation Trap

Suppose your app sends `POST /orders` to a payment or order service. The remote server **creates order #101**, but the network drops before the `201 Created` response reaches you—so you get a `TimeoutError`.

If your code blindly retries `POST /orders`:
- **Without idempotency:** The remote server creates **order #102** (duplicate order / double charge!).
- **With idempotency:**
  - `GET`, `PUT`, and `DELETE` are naturally idempotent—repeating them doesn't create duplicates.
  - For `POST`, sending an `Idempotency-Key` header lets the server recognize the retry and return the original order `#101` instead of creating a second one.

---

## Where This Shows Up

In `debugging/06-unsafe-retry-behavior/`, retrying a non-idempotent `create_order` operation after a simulated timeout creates duplicate records.

---

## Try It

Inspect `debugging/06-unsafe-retry-behavior/main.py` and see how an `Idempotency-Key` prevents the duplicate.

---

## What You Need to Understand

- Retrying a non-idempotent operation after a timeout can create duplicate records.
- Only retry automatically when the operation is idempotent or protected by an idempotency key.

---

## Checkpoint

1. Why can retrying after a `TimeoutError` cause duplicate records?
2. Which HTTP methods are safe to retry by default, and which one needs extra protection?
