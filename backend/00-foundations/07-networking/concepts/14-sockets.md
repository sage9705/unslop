# Sockets

*`00-foundations/07-networking/concepts/14-sockets.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Your program wants to send or receive data over the network. What is a socket?

---

## What a Socket Is

A **socket** is the endpoint of a network connection in your program. It is the API your program uses to talk to the network stack. A socket has an address (IP + port) and a type (TCP or UDP). Your program reads from and writes to the socket, and the operating system handles the packets.

---

## Socket Types

| Type | Protocol | Use |
|---|---|---|
| Stream socket | TCP | reliable, ordered byte stream |
| Datagram socket | UDP | individual, unreliable messages |

---

## Socket Operations

A TCP server socket:
1. `socket()`: create the socket.
2. `bind()`: attach to an IP and port.
3. `listen()`: wait for connections.
4. `accept()`: accept an incoming connection, getting a new socket for that client.
5. `recv()` / `send()`: read and write data.
6. `close()`: close the connection.

A TCP client socket:
1. `socket()`: create the socket.
2. `connect()`: connect to a server's IP and port.
3. `send()` / `recv()`: read and write data.
4. `close()`: close the connection.

---

## Where This Shows Up

Your shop HTTP server is built on sockets. `http.server` uses sockets under the hood: it binds to a port, listens, accepts connections, and reads/writes HTTP over those sockets.

---

## Try It

Create a Python TCP server with `socket.socket(socket.AF_INET, socket.SOCK_STREAM)`. Bind to `("localhost", 9000)`. Listen and accept. Connect with `curl` or a client. Send and receive data.

---

## What You Need to Understand

- a socket is your program's endpoint on the network
- stream sockets use TCP; datagram sockets use UDP
- server sockets: socket, bind, listen, accept, recv/send, close
- client sockets: socket, connect, send/recv, close

---

## Exercise

Write a Python TCP server that listens on port 9000, accepts one connection, reads a message, sends back "received: <message>", and closes. Write a client that connects, sends a message, prints the response, and closes.

---

## Checkpoint

Explain, in your own words:

1. What is a socket?
2. What is the difference between a stream socket and a datagram socket?
3. What are the socket operations for a TCP server and client?
