# Example: TCP Echo Server

*`00-foundations/07-networking/examples/04-tcp-echo-server/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What It Does

A TCP server that listens on a port and sends back whatever it receives (an echo server). Demonstrates sockets, bind, listen, accept, recv, and send.

## Concepts It Demonstrates

- [`14-sockets.md`](../../concepts/14-sockets.md), sockets
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md), TCP

## How to Run

```bash
python server.py
```

Then in another terminal:
```bash
python client.py
```
or
```bash
nc localhost 9000
```

## Sample Output

Server:
```
Listening on port 9000
Connection from ('127.0.0.1', 54321)
Received: hello
```

Client:
```
Connected to localhost:9000
Sent: hello
Received: hello
```

## Try Changing

- Change the port to 9001.
- Send a longer message and confirm it comes back.
- Close the server and confirm the client cannot connect.
