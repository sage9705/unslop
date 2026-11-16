# Debugging 01: Circular Imports

*`00-foundations/10-application-architecture/debugging/01-circular-imports/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I split my app into `routes.py` and `services.py`, and now Python crashes on startup with `ImportError: cannot import name ... from partially initialized module`!"

## Reproduce It

Run from inside this folder:

```bash
python routes.py
```

## Expected Behavior

`routes.py` should import cleanly without `ImportError`, and dependencies should flow strictly one way (`routes.py` → `services.py`).

## Investigate

1. Check what `routes.py` imports from `services.py`.
2. Check what `services.py` imports from `routes.py`.
3. Ask: why is `services.py` importing a route-layer helper in the first place?

<details>
<summary>Hint, if you're genuinely stuck</summary>

`services.py` imports `format_error` from `routes.py`, creating a cycle. Either return a plain error dict from `services.py` and let `routes.py` format it, or move `format_error` into a lower-level `responses.py` module.

</details>

## Self Check

Run `python -c "import routes; print(routes.handle_create_task({'title': 'Test'}))"` and confirm it prints a `201` response tuple without `ImportError`.
