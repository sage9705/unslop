# 14 - Authentication & Authorization

*`00-foundations/14-authentication-authorization/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

In `13-application-security`, you learned about trust boundaries, password storage, access control, and common vulnerabilities. Now you will turn those foundations into a working identity and access-control system.

The goal is to move from an API with no established user identity to a multi-user API where:
- Users can register accounts and sign in.
- The server identifies the user making each request.
- Server-side sessions and cookies are created, maintained, expired, and revoked.
- Users can only access resources they own or are permitted to access.
- Administrative permissions are separated from member permissions.
- Authentication and authorization failures are handled consistently and tested.

**Teaching approach:** We start with **server-side sessions and cookies**, then introduce token-based authentication and JWTs later so you understand what each solves.

---

## The Central Mental Model

Three distinct concepts are often mixed together:

| Concept | Question it answers |
|---|---|
| **Identity** | Who is this user? |
| **Authentication** | Can the user prove that identity? |
| **Authorization** | What is the authenticated user allowed to do? |

Every authenticated request passes through these stages:

```
Identity
  The account being represented
        |
        v
Authentication
  Verify the user and establish an authenticated session
        |
        v
Authorization
  Decide whether the user may perform the requested operation
        |
        v
Application operation
  Return the permitted result or deny access
```

Being authenticated (`401` passed) does **not** mean a user is authorized (`403` check) to access every resource.

---

## Prerequisites

Before starting, you should have completed `01-programming` through `13-application-security`, especially:
- `05-databases` (SQLite persistence and foreign keys)
- `08-http-deep-dive` (cookies, headers, stateless HTTP)
- `09-api-development` & `10-application-architecture` (endpoints, layers)
- `11-testing` & `12-error-handling-reliability` (automated tests and safe failures)
- `13-application-security` (password hashing, trust boundaries, CSRF, IDOR)

---

## Learning Path

1. **Part A — Identity & Accounts:** `01`–`05` (accounts, registration, password verification, login)
2. **Part B — Sessions & Cookies:** `06`–`12` (request context, server-side sessions, cookies, expiry, revocation, logout, middleware)
3. **Part C — Authorization & Permissions:** `13`–`15` (access control, RBAC, resource ownership)
4. **Part D — Account Lifecycle:** `16`–`17` (password reset, email verification, account status)
5. **Part E — Token-Based Authentication:** `18`–`21` (bearer tokens, JWTs, refresh tokens, revocation)
6. **Part F — Security & Operations:** `22`–`24` (CSRF on cookies, abuse prevention, audit events)

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Week | Focus | Expected result |
|---|---|---|
| 1 | Identity, registration, password verification, login | Users can register and authenticate |
| 2 | Sessions, cookies, expiration, revocation | Persistent authenticated sessions |
| 3 | Auth protection, roles, permissions, ownership | Secure multi-user API |
| 4 | Recovery, account status, CSRF, abuse prevention | Complete identity lifecycle |
| 5 | JWT concepts, design review, testing, project | Finished and tested implementation |

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | 24 lessons covering sessions, cookies, RBAC, ownership, recovery, and JWTs |
| `design/` | 6 architecture-before-code tasks (identity model, sessions, policies, session vs. token) |
| `examples/` | 14 small, runnable Python demonstrations |
| `exercises/` | 12 hands-on exercises from user modeling to auditing an insecure auth system |
| `projects/` | Upgrading the Task Management API into a full Authenticated Task Management API |
| `debugging/` | 9 realistic auth bugs (plaintext passwords, non-expiring sessions, IDOR, reused tokens) |
| `checkpoint.md` | Practical outcomes and multi-user authentication examination |

---

## Where This Leads

Next comes **`15-configuration-and-environment-management/`**—covering development, testing, and production environments, secrets management, database configuration, and safe startup validation.
