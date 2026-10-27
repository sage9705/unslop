# Exercise: Find Listening Ports

*`00-foundations/07-networking/exercises/04-find-listening-ports/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Use `netstat` to find which ports are listening and what programs use them.

## What You Need to Build

1. Start a server on a port (e.g. your shop server on 8000).
2. Run `netstat -an` and find your server's port in `LISTENING` state.
3. Identify three other listening ports on your machine.
4. For each, guess what program uses it.
5. Make a request with `curl` and watch the state change to `ESTABLISHED`.

## Concepts You'll Need

- [`09-ports-and-network-endpoints.md`](../../concepts/09-ports-and-network-endpoints.md)
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md)

## Self Check

```bash
netstat -an
```

Should show your server's port in `LISTENING` state.

## Verify

Run from inside the folder:

```bash
curl http://localhost:8000/
```

Then run `netstat -an` again. Your port should show an `ESTABLISHED` connection.
