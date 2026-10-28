# Networking Checkpoint

*`00-foundations/07-networking/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that's useful information. Go back to the relevant file in `concepts/` or `tools/` and spend more time there.

The bar is simple: you should be able to find your IP address, explain DNS and routing, distinguish TCP from UDP, build a TCP client and server, and diagnose a connection failure using real tools without reading it off the screen.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first. If you get stuck on one, that tells you exactly where to go back and review.

1. Why do networks exist? What problem do they solve?
2. What is the difference between local and remote communication?
3. What is a network interface, and how many does your computer have?
4. What is an IP address, and what does it identify?
5. What is the difference between a private IP and a public IP?
6. How does routing move a packet from one network to another?
7. What is a domain name, and why do we use them instead of IP addresses?
8. What does DNS do, and what happens when you look up a name?
9. What is a port, and what does it identify?
10. What are the network layers, and what does each one do?
11. What is the difference between TCP and UDP?
12. What does a socket do, and how do you create one?
13. What happens when you trace a network request from browser to server?

---

## Part 2: Build Something New

Every exercise so far has described its steps in detail. This one leaves the design to you.

**The problem:** Build a small TCP-based "time server" and client. The real deliverable is using sockets, understanding the connection, and diagnosing problems with real tools.

### Setup

1. Make a new empty folder anywhere, for example `time-service/`.
2. Create `server.py` using Python's `socket` module.
3. Create `client.py` using Python's `socket` module.

### What the system must do

Work through it the way the rest of Unslop has taught you:

- **Start the server.** It listens on a port (e.g. 9000) on localhost.
- **Client connects.** The client opens a TCP connection to the server.
- **Server responds.** When a client connects, the server sends the current time and closes the connection.
- **Client reads.** The client reads the time and prints it.
- **Use real tools.** While the server is running, use `netstat` to confirm it is listening. Use `ping` to confirm localhost is reachable.
- **Trace the request.** Think through each layer: application, transport, network, link.

### Then break it on purpose

Stop the server and try to connect. Confirm the connection is refused. Use a wrong port. Confirm the connection fails. Change the server's IP to something wrong. Confirm the client cannot connect.

### Verify your work

From inside your folder:

- Start the server in one terminal.
- Run `netstat` to confirm it is listening on the port.
- Run the client in another terminal. Confirm it receives the time.
- Stop the server. Run the client again. Confirm the connection is refused.

---

## Part 3: The Final Question

Close the file. Do not look at your code or your terminal.

Can you explain, from memory, what an IP address is, what a port is, how DNS works, how TCP differs from UDP, what a socket does, and what happens when a connection is refused?

If yes, you are ready to move on. If not, that's useful information. Go back to the part that felt uncertain:`concepts/04-ip-addresses.md`, `concepts/05-private-and-public-ip.md`, `concepts/06-how-routing-works.md`, `concepts/08-dns.md`, `concepts/09-ports-and-network-endpoints.md`, `concepts/11-transport-protocols.md`, `concepts/12-tcp-fundamentals.md`, `concepts/13-udp-fundamentals.md`, or `concepts/14-sockets.md`. Return when it feels solid.

---

## What's Next

Once this genuinely feels solid, move on to the next module in the Foundations path. Networks connect your programs to the world. Everything you build after this runs on a network you understand.

Everything you just practiced, finding IP addresses, using DNS, distinguishing TCP from UDP, building sockets, diagnosing connection failures, is the same skill you will use on real projects: a solo script or a production deployment, the scale changes, the layers stay the same.
