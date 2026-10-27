# Exercise: Build a TCP Client

*`00-foundations/07-networking/exercises/06-build-a-tcp-client/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Build a TCP client that connects to a server, sends a message, reads the response, and closes.

## What You Need to Build

1. Create `client.py` using Python's `socket` module.
2. Connect to `localhost:9000`.
3. Send a message (e.g. "hello").
4. Read the response.
5. Print the response and close the connection.
6. Handle connection refused gracefully (print a message, do not crash).

## Concepts You'll Need

- [`14-sockets.md`](../../concepts/14-sockets.md)
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md)

## Self Check

```bash
python client.py
```

Should connect to a running server, send a message, and print the response.

## Verify

Run from inside the folder:

```bash
python client.py
```

Against a server that is not running, it should print a friendly error, not a traceback.
