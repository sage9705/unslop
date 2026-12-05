# Debugging 06: Unprotected Endpoints

*`00-foundations/13-application-security/debugging/06-unprotected-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"An automated script hit `POST /login` 50 times in one second, and the server allowed every single attempt!"

## Reproduce It

```bash
python main.py
```

## Expected Behavior

After a small threshold (e.g., 5 attempts in 60 seconds per client IP), further requests should be rejected with `429 Too Many Requests`.

## Investigate

1. Check `handle_login_attempt()` in [`main.py`](./main.py).
2. Notice there is no rate limiter tracking requests per IP.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Track request timestamps per `client_ip` within a sliding window and return `429` once `len(recent) >= max_requests`.

</details>

## Self Check

Running `main.py` allows the first 5 attempts and returns `429` for attempts 6 through 10.
