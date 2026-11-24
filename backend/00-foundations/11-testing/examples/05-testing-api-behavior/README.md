# Example 05: Testing API Behavior

*`00-foundations/11-testing/examples/05-testing-api-behavior/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Starts a real `HTTPServer` on an ephemeral port (`("localhost", 0)`) in a background thread and tests externally observable HTTP behavior (status codes, `Content-Type`, JSON payloads) using `urllib.request`.

## How to Run

From inside `05-testing-api-behavior/`:

```bash
python -m unittest discover -s tests -v
```
