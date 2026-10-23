# Debugging: Server Not Starting

*`00-foundations/06-first-server/debugging/01-server-not-starting/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I ran `python server.py` and nothing happened. No error, but no server either. Or it crashed immediately."

## Reproduce It

```bash
python server.py
```

If it crashes, read the traceback. If it hangs without serving, check whether it is actually listening.

## Investigate

1. Is there a syntax error? Python reports it at startup.
2. Is `serve_forever()` called? Without it, the script starts and exits immediately.
3. Is the handler class passed to `HTTPServer`? Forgetting it means no requests are handled.
4. Is there an import error? `http.server` is standard library, but a typo breaks it.

## Fix It

1. Fix syntax errors reported by Python.
2. Call `server.serve_forever()` to keep the server running.
3. Pass the handler class: `HTTPServer(("localhost", 8000), MyHandler)`.
4. Fix import names.

<details>
<summary>Hint, if you're genuinely stuck</summary>

A minimal working server needs: import HTTPServer and BaseHTTPRequestHandler, subclass the handler with at least one `do_*` method, create `HTTPServer(("localhost", 8000), MyHandler)`, and call `serve_forever()`.

</details>

## Self Check

```bash
python server.py
```

In another terminal:

```bash
curl http://localhost:8000/
```

Should get a response, not "connection refused".
