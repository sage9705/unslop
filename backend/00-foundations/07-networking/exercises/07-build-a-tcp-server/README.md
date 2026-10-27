# Exercise: Build a TCP Server

*`00-foundations/07-networking/exercises/07-build-a-tcp-server/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a TCP server that listens on a port, accepts a connection, reads a message, sends a response, and closes.

## What You Need to Build

1. Create `server.py` using Python's `socket` module.
2. Bind to `localhost:9000`.
3. Listen for connections.
4. Accept a connection.
5. Read the client's message.
6. Send back "received: <message>".
7. Close the connection.
8. Handle the server not being able to bind (port in use) gracefully.

## Concepts You'll Need

- [`14-sockets.md`](../../concepts/14-sockets.md)
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md)

## Self Check

```bash
python server.py
```

Should start and listen on port 9000. Use `netstat -an` to confirm.

## Verify

Run from inside the folder:

```bash
python server.py
```

Then in another terminal, connect with `nc localhost 9000` or your client from exercise 06. Send a message and confirm you get "received: <message>" back.
