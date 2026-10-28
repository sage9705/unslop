# Debugging: Connection Refused

*`00-foundations/07-networking/debugging/02-connection-refused/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I tried to connect to the server and got 'connection refused.'"

## Reproduce It

```bash
curl http://localhost:8000/
```

Error: `connection refused` or `connect ECONNREFUSED`.

## Investigate

1. Is the server running at all? If no process is listening, the operating system refuses the connection.
2. Is the server listening on the port you think? Run `netstat -an` and check the port.
3. Are you connecting to the right IP and port? A typo in the port connects to nothing.

## Fix It

1. Start the server.
2. Confirm it is listening on the expected port with `netstat -an`.
3. Connect to the correct IP and port.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`connection refused` means the network is fine, but nothing is listening on that port. Start the server.

</details>

## Self Check

```bash
netstat -an | findstr 8000
curl http://localhost:8000/
```

`netstat` shows port 8000 listening. `curl` succeeds.
