# Authentication & Authorization Checkpoint

*`00-foundations/14-authentication-authorization/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

Passing this checkpoint means you understand how identity is established, maintained, and enforced throughout a multi-user backend application—not merely how to wire up a login route.

---

## Required Practical Outcomes

Before moving on, you should be able to:
- Explain the difference between **identity**, **authentication**, and **authorization**.
- Implement user registration with email normalization, uniqueness, and slow salted password hashing.
- Authenticate users via `POST /auth/login` without leaking whether email or password failed.
- Create server-side sessions (`secrets.token_urlsafe(32)`, stored hashed) and set secure `HttpOnly; SameSite=Lax` cookies.
- Enforce idle and absolute session expiration, plus server-side revocation (`logout`, `logout-all`).
- Protect routes using a shared authentication dependency.
- Enforce role-based permissions (`member`, `project_manager`, `admin`) and object-level resource ownership.
- Implement password recovery with expiring, single-use, hashed tokens that revoke active sessions.
- Explain the tradeoffs between server-side sessions and JWTs, and identify CSRF risks on cookie-based auth.

---

## Practical Examination

Take your **Authenticated Task Management API** (from `projects/01-authenticated-task-management-api/`), add a second user, and demonstrate **both through API requests and automated `unittest` tests**:

1. Both User A and User B can register and sign in.
2. Each user can create and manage their own tasks.
3. User A **cannot** retrieve, modify, or delete User B's task by changing a task ID (`403`).
4. A `member` user **cannot** perform `admin`-only operations (`403`).
5. Logging out invalidates the session on the server (`401` on replay).
6. An expired session cannot access protected endpoints (`401`).

---

## What's Next

Next is **`15-configuration-and-environment-management/`**—covering development, testing, and production environments, secrets and key management, database configuration, and safe startup validation.
