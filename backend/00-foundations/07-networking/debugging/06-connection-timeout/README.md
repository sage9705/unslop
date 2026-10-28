# Debugging: Connection Timeout

*`00-foundations/07-networking/debugging/06-connection-timeout/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I try to connect to the server and it just hangs. Eventually it times out."

## Reproduce It

```bash
curl http://203.0.113.5:8000/
```

The command hangs and eventually reports a timeout.

## Investigate

1. Is the server reachable at all? `ping 203.0.113.5`. If ping fails, the network path is broken.
2. Is the server listening on the public IP? If it listens on `127.0.0.1` only, external connections cannot reach it.
3. Is a firewall blocking port 8000? Firewalls drop packets silently, causing timeouts (unlike `connection refused` which is an explicit rejection).
4. Is the server on a different network? A public IP may not be reachable from your network without routing or VPN.

## Fix It

1. Confirm `ping` works. If not, fix the network path first.
2. Make the server listen on `0.0.0.0` so external connections can reach it.
3. Open port 8000 in the firewall.
4. Confirm you are on a network that can reach the server.

<details>
<summary>Hint, if you're genuinely stuck</summary>

`connection refused` means something is actively rejecting. `timeout` means nothing is responding: firewall, wrong IP, or server not listening externally.

</details>

## Self Check

```bash
ping 203.0.113.5
curl http://203.0.113.5:8000/
```

Ping responds. `curl` succeeds instead of timing out.
