# Exercise 08: Handle Temporary Failures

*`00-foundations/12-error-handling-reliability/exercises/08-handle-temporary-failures/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

An API calls a simulated external metadata service that occasionally times out or returns `503`.

## What You Need to Build

Write `fetch_metadata_with_retry(fetch_fn, max_attempts=3, timeout=1.0)`:
1. Retry only on `TimeoutError` or `TransientServiceError`.
2. Fail fast (do **not** retry) on `ValueError` or `400`/`404` permanent errors.
3. Wait briefly between attempts and re-raise after `max_attempts` failures.
4. Write `unittest` tests covering: succeeds on attempt 2, fails after 3 attempts, and does not retry permanent errors.
