# Exercise: Understand Localhost

*`00-foundations/07-networking/exercises/02-understand-localhost/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Demonstrate that `localhost` only works on the same machine, and that a server listening on `localhost` rejects connections from other interfaces.

## What You Need to Build

1. Create a simple TCP or HTTP server that listens on `localhost:9000`.
2. From the same machine, connect to `http://localhost:9000/` and confirm it works.
3. From the same machine, connect to `http://127.0.0.1:9000/` and confirm it works.
4. Try to connect from another device on your network using your computer's private IP (`http://192.168.x.x:9000/`). Confirm it fails.
5. Change the server to listen on `0.0.0.0:9000` and confirm the other device can now reach it.

## Concepts You'll Need

- [`03-network-interfaces.md`](../../concepts/03-network-interfaces.md)
- [`02-local-vs-remote-communication.md`](../../concepts/02-local-vs-remote-communication.md)

## Self Check

```bash
curl http://localhost:9000/
```

Should succeed on the same machine.

## Verify

Run from inside the folder:

```bash
curl http://127.0.0.1:9000/
```

Should succeed. Then try your private IP from another device; it should fail until you listen on `0.0.0.0`.
