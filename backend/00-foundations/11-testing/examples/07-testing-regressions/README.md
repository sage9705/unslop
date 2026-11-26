# Example 07: Testing Regressions

*`00-foundations/11-testing/examples/07-testing-regressions/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

Demonstrates a regression test: guarding against a bug where `patch_task` accidentally reset omitted fields (`priority`) back to `"medium"`.

## How to Run

```bash
python -m unittest -v
```
