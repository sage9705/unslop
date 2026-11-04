# Idempotency and Repeated Requests

*`00-foundations/09-api-development/concepts/14-idempotency-and-repeated-requests.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when a client sends the same request twice because the network dropped before it received the first response?

---

## The Retry Problem

Imagine a mobile app on a flaky train connection sends:

```
POST /orders
{"item": "Keyboard", "quantity": 1}
```

The server receives the request, creates order `#101`, and tries to send `201 Created`. Halfway back, the mobile connection drops.

The mobile app does not know whether the server ever received the request. So it retries:

```
POST /orders
{"item": "Keyboard", "quantity": 1}
```

Without protection, the server creates order `#102`—two identical orders!

---

## Idempotent vs. Non-Idempotent Operations

In `08-http-deep-dive`, you learned that an **idempotent** operation produces the same result whether it runs once or multiple times:

- **`GET /tasks/12`**: Idempotent (and safe). Calling it 10 times changes nothing.
- **`PUT /tasks/12`** with `{"title": "Learn SQL", "completed": true}`: Idempotent. Calling it twice leaves task `12` in the exact same state.
- **`PATCH /tasks/12`** with `{"completed": true}`: Setting a field to a specific value is idempotent. (Though a relative operation like `{"increment_views": 1}` is not.)
- **`DELETE /tasks/12`**: Idempotent in effect—after one or more deletes, task `12` is gone. (The first call returns `204`, subsequent calls return `404`.)
- **`POST /tasks`**: **Not idempotent.** Calling it twice creates two separate tasks with two different IDs.

---

## Idempotency Keys (Conceptually)

How can a `POST` request be made safe to retry? With an **idempotency key**.

1. Before sending `POST /orders`, the client generates a unique token (like a UUID) and sends it in a header:
   ```
   Idempotency-Key: 9b1deb4d-3b7d-4bad-9bdd-2b0d7b3dcb6d
   ```
2. On the **first** request, the server processes it, creates order `#101`, and stores the key alongside the saved response.
3. If the client **retries** with the exact same `Idempotency-Key`, the server sees the key already exists and returns the original `201 Created` response for order `#101` instead of creating order `#102`.

*(Distributed idempotency and payment-grade retry systems have subtleties we will explore later; for now, understand why repeated `POST` requests cause duplicates and how idempotency keys solve the problem.)*

---

## Where This Shows Up

Payment APIs like Stripe and modern order-processing APIs require `Idempotency-Key` headers on `POST` requests so mobile and web clients can retry safely after timeouts.

---

## Try It

Which of these requests are safe to retry automatically after a network timeout?

1. `GET /projects/8`
2. `POST /tasks` (without an idempotency key)
3. `PUT /tasks/12` with `{"title": "Read docs", "completed": false}`
4. `DELETE /tasks/12`

---

## What You Need to Understand

- Networks drop responses, forcing clients to retry requests.
- `GET`, `PUT`, and `DELETE` are idempotent by HTTP design; `POST` is not.
- Repeating a `POST` request without protection creates duplicate resources.
- An `Idempotency-Key` lets a server recognize a retried `POST` and return the original result.

---

## Checkpoint

1. Why might a client send the exact same `POST` request twice?
2. Why is `PUT /tasks/12` idempotent while `POST /tasks` is not?
3. How does an `Idempotency-Key` prevent duplicate creation on retries?
