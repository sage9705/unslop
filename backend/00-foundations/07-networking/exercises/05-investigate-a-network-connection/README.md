# Exercise: Investigate a Network Connection

*`00-foundations/07-networking/exercises/05-investigate-a-network-connection/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Trace a real network connection: DNS, TCP, and HTTP.

## What You Need to Build

1. Start your shop server on `localhost:8000`.
2. Run `curl -v http://localhost:8000/products`.
3. Identify each step: DNS (skipped for localhost), TCP connection, HTTP request, HTTP response.
4. Run `netstat -an` during the request and find the `ESTABLISHED` connection.
5. Confirm the status code is 200 and the body is JSON.

## Concepts You'll Need

- [`10-network-layers.md`](../../concepts/10-network-layers.md)
- [`12-tcp-fundamentals.md`](../../concepts/12-tcp-fundamentals.md)
- [`15-tracing-a-network-request.md`](../../concepts/15-tracing-a-network-request.md)

## Self Check

```bash
curl -v http://localhost:8000/products
```

Should show `HTTP/1.1 200 OK` and a JSON body.

## Verify

Run from inside the folder:

```bash
netstat -an
```

Find your server's port in `ESTABLISHED` state while the connection is active.
