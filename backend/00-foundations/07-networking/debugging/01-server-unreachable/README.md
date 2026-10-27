# Debugging: Server Unreachable

*`00-foundations/07-networking/debugging/01-server-unreachable/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I cannot reach the shop server from my laptop. `curl http://192.168.1.50:8000/` times out."

## Reproduce It

```bash
curl http://192.168.1.50:8000/
```

The request hangs and times out.

## Investigate

1. Is the server running? On the server machine, run `netstat -an` and confirm port 8000 is `LISTENING`.
2. Is the server listening on the right interface? If it listens on `127.0.0.1`, only the same machine can reach it. It must listen on `0.0.0.0` or the specific interface IP.
3. Is a firewall blocking port 8000? Check firewall rules.
4. Are the machines on the same network? `ping 192.168.1.50` from your laptop. If ping fails, they are not on the same network or the server's machine is blocking ping.

## Fix It

1. Start the server listening on `0.0.0.0:8000`.
2. Open port 8000 in the firewall.
3. Confirm both machines are on the same network.
4. Retry `curl http://192.168.1.50:8000/`.

<details>
<summary>Hint, if you're genuinely stuck</summary>

First `ping` the server's IP. If ping works, the network is fine. Then check `netstat` on the server to see if port 8000 is listening and on which address.

</details>

## Self Check

```bash
ping 192.168.1.50
netstat -an | findstr 8000
```

Ping should respond. `netstat` should show port 8000 listening.
