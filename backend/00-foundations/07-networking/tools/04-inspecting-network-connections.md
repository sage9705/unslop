# Tool: Inspecting Network Connections

*`00-foundations/07-networking/tools/04-inspecting-network-connections.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Tool**

## What It Does

Shows every network connection and listening port on your machine, using `netstat`.

## The Command

**Windows/Linux/Mac:**
```bash
netstat -an
```

## What to Look For

- **Local Address:** your IP and port.
- **Foreign Address:** the other side's IP and port.
- **State:** `LISTENING` (waiting for connections), `ESTABLISHED` (active connection), `TIME_WAIT` (recently closed).
- **Proto:** `TCP` or `UDP`.

## Sample Output

```
Proto  Local Address          Foreign Address        State
TCP    0.0.0.0:8000           0.0.0.0:0              LISTENING
TCP    192.168.1.15:54321     93.184.216.34:443      ESTABLISHED
TCP    127.0.0.1:8000         127.0.0.1:54322        ESTABLISHED
```

## Try It

1. Start your shop server on port 8000.
2. Run `netstat -an`. Look for `0.0.0.0:8000` or `127.0.0.1:8000` in `LISTENING` state.
3. Make a request with `curl`. Look for an `ESTABLISHED` connection.

## Concepts

- [`09-ports-and-network-endpoints.md`](../../concepts/09-ports-and-network-endpoints.md)
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md)
