# Debugging: Port Not Listening

*`00-foundations/07-networking/debugging/05-port-not-listening/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"The server is running but clients cannot connect. `netstat` does not show the port."

## Reproduce It

```bash
netstat -an | findstr 8000
```

No output: nothing is listening on port 8000.

## Investigate

1. Is the server actually running? Check the process list.
2. Did the server crash on startup? Check for error messages.
3. Is the server listening on a different port? Maybe it started on 8001 instead of 8000.
4. Is the server bound to `0.0.0.0` or `127.0.0.1`? `netstat` shows the address.

## Fix It

1. Start the server if it is not running.
2. Fix startup errors.
3. Confirm the port in `netstat`.
4. Connect to the port the server is actually using.

<details>
<summary>Hint, if you're genuinely stuck</summary>

If `netstat` shows nothing on 8000, nothing is listening. Start the server and check `netstat` again.

</details>

## Self Check

```bash
netstat -an | findstr 8000
```

Should show port 8000 in `LISTENING` state.
