# Debugging 06: Unsafe Retry Behavior

*`00-foundations/12-error-handling-reliability/debugging/06-unsafe-retry-behavior/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"When creating an order timed out on the first attempt, our retry logic ran `create_order` again and created **two** identical orders!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

Retrying the same order creation request after an uncertain timeout must **not** create duplicate orders.

## Investigate

1. Trace `submit_order_with_retry()` in [`main.py`](./main.py).
2. Notice that the server processed attempt 1 before raising `TimeoutError` on the response—so attempt 2 created a second order.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Generate an `idempotency_key` before the retry loop and pass it to `server_create_order(item, idempotency_key)`. On the server side, store seen keys and return the existing order if the same key is retried.

</details>

## Self Check

Running `main.py` results in only **1** order in `ORDERS`, even though the client retried after a simulated timeout.
