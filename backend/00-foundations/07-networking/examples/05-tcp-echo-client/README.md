# Example: TCP Echo Client

*`00-foundations/07-networking/examples/05-tcp-echo-client/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A TCP client that connects to the echo server, sends a message, reads the echoed response, and closes. Demonstrates socket connect, send, and recv.

## Concepts It Demonstrates

- [`14-sockets.md`](../../concepts/14-sockets.md), sockets
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md), TCP

## How to Run

First start the server from `04-tcp-echo-server`:
```bash
python server.py
```

Then run the client:
```bash
python client.py
```

## Sample Output

```
Connected to localhost:9000
Sent: hello
Received: hello
```

## Try Changing

- Send a different message.
- Connect to a wrong port and confirm the connection is refused.
- Connect to a wrong IP and confirm it fails.
