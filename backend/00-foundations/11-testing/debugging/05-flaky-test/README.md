# Debugging 05: Flaky Test

*`00-foundations/11-testing/debugging/05-flaky-test/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"This test passes most of the time, then randomly fails without anyone changing the code!"

## Reproduce It

Run the test 10 times in a row:

```bash
python -m unittest -v
```

## Investigate

1. Inspect [`test_flaky.py`](./test_flaky.py).
2. Notice what non-deterministic behavior (`time.time()` / `random` / dictionary or millisecond race) causes the assertion to fail intermittently.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`generate_token()` uses `int(time.time() * 1000)` twice in rapid succession; when both calls land in the same millisecond, `token_a == token_b` fails! Pass a deterministic counter/clock or use `secrets.token_hex(8)` / `uuid.uuid4().hex` instead of millisecond timestamps for uniqueness.

</details>

## Self Check

Run the test 20 times in a loop and confirm zero failures.
