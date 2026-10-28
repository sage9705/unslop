# Debugging: Wrong Network Address

*`00-foundations/07-networking/debugging/04-wrong-network-address/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Report

"I am connecting to the wrong machine. `curl http://192.168.1.50:8000/` reaches a different server or nothing at all."

## Reproduce It

```bash
curl http://192.168.1.50:8000/
```

You get a response from an unexpected server, or no response.

## Investigate

1. Is `192.168.1.50` the right IP? IP addresses can change (DHCP). Run `ipconfig` on the server machine and confirm its current address.
2. Are you on the same network? If you are on a different Wi-Fi, `192.168.1.50` refers to a different machine or nothing.
3. Did you mix up public and private IP? A private address like `192.168.1.50` only works on the local network.

## Fix It

1. Get the server's current IP with `ipconfig` or `ifconfig`.
2. Use that address in your client.
3. If the server's IP changes often, use a domain name with DNS, or a static IP.

<details>
<summary>Hint, if you're genuinely stuck</summary>

Private IP addresses are assigned by DHCP and can change. Always confirm the current address before assuming it is the same.

</details>

## Self Check

```bash
ipconfig
```

The server machine's current address should match the address you use in your client.
