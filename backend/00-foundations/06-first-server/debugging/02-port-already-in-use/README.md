# Debugging: Port Already in Use

*`00-foundations/06-first-server/debugging/02-port-already-in-use/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I ran `python server.py` and got 'Address already in use.' Another server is on port 8000."

## Reproduce It

```bash
python server.py
```

The error: `OSError: [Errno 98] Address already in use` or `OSError: [WinError 10048]`.

## Investigate

Something else is listening on port 8000. It might be a previous run of your server that did not shut down, or another program. Check what is using the port:

```bash
# On Linux/Mac:
lsof -i :8000
# On Windows:
netstat -ano | findstr 8000
```

## Fix It

1. Stop the existing server (Ctrl+C in its terminal, or kill the process).
2. Or change your server to a different port: `HTTPServer(("localhost", 8001), MyHandler)`.
3. Confirm the new port works with `curl`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

If you cannot find the old process, change your port to 8001 or 9000 and try again.

</details>

## Self Check

```bash
python server.py
```

Should start without the "address already in use" error. Then `curl http://localhost:8000/` (or your new port) should respond.
