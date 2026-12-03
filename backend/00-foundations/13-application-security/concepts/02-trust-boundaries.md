# Trust Boundaries

*`00-foundations/13-application-security/concepts/02-trust-boundaries.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Which parts of an application can be trusted, and where must every piece of data be checked?

---

## Crossing the Boundary

```
Browser / External Client
          |
          |  Untrusted input (HTTP method, path, headers, JSON body)
          v
=== TRUST BOUNDARY ===
          |
          v
     Python API  (validates, checks permissions, parameterizes SQL)
          |
          v
       Database
```

A **trust boundary** is any point where data or control passes from an untrusted source into a trusted component.

Crucially, **requests from your own frontend are still untrusted**: anyone can bypass your browser UI and send raw requests directly with `curl` or a script.

---

## Where This Shows Up

In `design/01-identifying-trust-boundaries.md`, you will map every trust boundary in the Task Management API.

---

## Try It

Suppose your frontend disables a "Delete" button for non-owners. Why is that **not** a security boundary?

---

## What You Need to Understand

- All external input (clients, browsers, third-party webhooks) crosses a trust boundary.
- Never rely on frontend UI checks alone—enforce validation and access control on the server.

---

## Checkpoint

1. What is a trust boundary?
2. Why isn't a request from your own web frontend automatically trustworthy?
