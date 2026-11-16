# Debugging 02: Unexpected Dependencies

*`00-foundations/10-application-architecture/debugging/02-unexpected-dependencies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to call `services.create_task()` from a simple CLI seed script, and it crashed with `AttributeError: 'NoneType' object has no attribute 'send_response'`!"

## Reproduce It

Run the CLI script:

```bash
python cli_seed.py
```

## Expected Behavior

`services.create_task()` should contain pure business logic and work whether called from an HTTP handler or a CLI script—returning `(task, error)` instead of calling `handler.send_response(...)`.

## Investigate

1. Inspect `services.py` and see why `create_task` accepts `http_handler`.
2. Notice how `services.py` is tightly coupled to `BaseHTTPRequestHandler`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Remove `http_handler` from `services.create_task(title)`. Have `create_task` return `(task_dict, None)` or `(None, error_message)`, and let HTTP handlers handle `send_response`.

</details>

## Self Check

`python cli_seed.py` runs cleanly and prints the created task dictionary.
