# 13 - Application Security

*`00-foundations/13-application-security/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

At this point, you have built the Task Management API, connected it to SQLite, organized its layers, written tests, and handled runtime failures.

Now we introduce a different question:

> **What happens when someone deliberately uses our application in a way we never intended?**

Consider what can go wrong even when an application appears to work normally:
- Someone sends SQL inside an input field to manipulate a database query.
- A user changes an ID in the URL to read another user's private project.
- An unhandled error leaks database details to the client.
- A developer accidentally commits a database password to Git.
- Someone floods an endpoint with thousands of requests.
- A user submits text that executes as HTML or JavaScript when displayed in a browser.

Security is not a single library you import at the end. It is a series of deliberate decisions across every layer of your application.

---

## The Central Mental Model

A request crosses several security boundaries:

```
CLIENT
  The source of incoming information
        |
        v
TRUST BOUNDARY
  Incoming data must not automatically be trusted
        |
        v
APPLICATION
  Validation, business rules, and access checks
        |
        v
DATABASE
  Protected application data
```

---

## Prerequisites

Before starting, you should have completed:
- `01-programming` through `12-error-handling-reliability`

You should be comfortable with Python, SQLite parameterized queries, HTTP headers/cookies, API validation, application layers, and `unittest`.

---

## What You'll Understand

- Why application security matters (Confidentiality, Integrity, Availability).
- What trust boundaries and attack surfaces are.
- Input validation vs. context-specific output encoding (XSS).
- How SQL injection happens and why parameterized queries stop it.
- The difference between authentication and authorization.
- Why passwords must be hashed with slow algorithms and salts—never plain text or raw SHA-256.
- Resource ownership and object-level access control (IDOR).
- CSRF vs. CORS at a practical level.
- Protecting secrets, least privilege, avoiding information disclosure, rate limiting, dependency security, security headers, and basic threat modeling.

---

## Learning Path

```mermaid
flowchart TD
    A[Why Application Security Matters] --> B[Trust Boundaries]
    B --> C[Understanding Attack Surfaces]
    C --> D[Input Validation and Sanitization]
    D --> E[SQL Injection]
    E --> F[Output Encoding and XSS]
    F --> G[Authentication vs Authorization]
    G --> H[Password Storage]
    H --> I[Access Control and Ownership]
    I --> J[CSRF and Cross-Origin Requests]
    J --> K[Secrets and Configuration]
    K --> L[Least Privilege]
    L --> M[Sensitive Data and Information Disclosure]
    M --> N[Rate Limiting and Abuse Prevention]
    N --> O[Dependency Security]
    O --> P[Security Headers and HTTPS]
    P --> Q[Introduction to Threat Modeling]
```

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Area | Suggested time |
|---|---|
| Security fundamentals and trust boundaries | 1–2 days |
| Input handling and SQL injection | 2–3 days |
| Authentication and access-control concepts | 2–3 days |
| Passwords, secrets, and sensitive data | 2 days |
| CSRF, XSS, and request abuse | 2–3 days |
| Dependency security and security review | 1–2 days |
| Project and checkpoint | 2–3 days |
| **Total** | **3–4 weeks** |

---

## How This Builds on Previous Folders

| Previous folder | What it contributes |
|---|---|
| `01-programming` | Program execution and data manipulation |
| `02-terminal` | Processes and environment variables |
| `03-files-and-data` | Data representation and storage |
| `04-git` | Tracking changes and consequences of exposed secrets |
| `05-databases` | SQL, constraints, and parameterized queries |
| `06-first-server` | Server request handling |
| `07-networking` | Communication between computers |
| `08-http-deep-dive` | Headers, cookies, and HTTP behavior |
| `09-api-development` | Validating requests and API contracts |
| `10-application-architecture` | Where security responsibilities belong |
| `11-testing` | Verifying security protections |
| `12-error-handling-reliability` | Avoiding unsafe failure behavior |
| `13-application-security` | Recognizing and reducing application vulnerabilities |

---

## Where This Leads

Here we establish the security concepts around identity, permissions, and protection. Next comes **`14-authentication-and-authorization`**, where you will build full user registration, password verification, sessions, cookies, tokens, and authorization policies.
