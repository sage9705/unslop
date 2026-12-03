# Security Headers and HTTPS

*`00-foundations/13-application-security/concepts/16-security-headers-and-https.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you protect data while it travels across the network and tell browsers to enforce stricter safety rules?

---

## HTTPS Protects Data in Transit

Plain HTTP sends headers, cookies, and JSON bodies in **cleartext**—anyone on the same Wi-Fi network can read or modify them. **HTTPS** (HTTP over TLS) encrypts the connection between client and server so attackers cannot eavesdrop or tamper in transit.

## Key Security Headers

Servers can also send HTTP response headers that instruct browsers to behave safely:
- **`Strict-Transport-Security` (HSTS):** Tells the browser to always use HTTPS.
- **`X-Content-Type-Options: nosniff`:** Prevents the browser from guessing MIME types incorrectly.
- **`Content-Security-Policy` (CSP):** Restricts where scripts and styles can load from (helping mitigate XSS).
- **`Referrer-Policy`:** Limits what URL info is sent when navigating away.

*(TLS certificates and detailed CSP tuning belong in Production and Frontend sections.)*

---

## Where This Shows Up

In `examples/03-safe-error-responses/server.py`, adding `X-Content-Type-Options: nosniff` is a one-line defense on API responses.

---

## Try It

Run `curl -I https://example.com` and inspect which security headers the response includes.

---

## What You Need to Understand

- HTTPS encrypts traffic in transit to prevent eavesdropping and tampering.
- Security headers (`HSTS`, `X-Content-Type-Options`, `CSP`, `Referrer-Policy`) add browser-level protections.

---

## Checkpoint

1. What does HTTPS protect against that plain HTTP does not?
2. What does `X-Content-Type-Options: nosniff` tell the browser?
