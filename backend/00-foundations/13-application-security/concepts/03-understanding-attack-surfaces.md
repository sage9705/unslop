# Understanding Attack Surfaces

*`00-foundations/13-application-security/concepts/03-understanding-attack-surfaces.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Where are all the places an attacker can probe or interact with your application?

---

## What an Attack Surface Is

An application's **attack surface** is the sum of all entry points where external data enters or sensitive operations occur:
- HTTP endpoints (`GET`, `POST`, `PATCH`, `DELETE`)
- URL paths, query parameters, headers, cookies, and JSON bodies
- File uploads and downloads
- Database queries
- Authentication/login endpoints
- Third-party dependencies
- Exposed configuration or debug endpoints

Reducing unused endpoints, disabling debug routes in production, and removing unused packages all **shrink** your attack surface.

---

## Where This Shows Up

Every new route or query parameter you add to `server.py` expands your API's attack surface and needs validation and access checks.

---

## Try It

List 5 parts of the Task Management API's attack surface.

---

## What You Need to Understand

- Every endpoint, input field, dependency, and exposed config is part of your attack surface.
- Keeping your API minimal and disabling unused features reduces risk.

---

## Checkpoint

1. What is an attack surface?
2. How does removing an unused debug endpoint improve security?
