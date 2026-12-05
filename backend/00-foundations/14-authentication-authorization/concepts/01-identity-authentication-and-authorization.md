# Identity, Authentication, and Authorization

*`00-foundations/14-authentication-authorization/concepts/01-identity-authentication-and-authorization.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Why does logging in (`200 OK`) not automatically mean a user can perform every action in an application?

---

## Three Separate Responsibilities

| Concept | Question | Example |
|---|---|---|
| **Identity** | Who is this user? | User `#42` (`ada@example.com`, role `member`) |
| **Authentication** | Can the user prove that identity? | Verifying password or valid session cookie (`401` if invalid) |
| **Authorization** | What is the authenticated user allowed to do? | Checking if User `#42` owns Task `#9` (`403` if denied) |

Treating authentication and authorization as separate layers prevents a common mistake: assuming any logged-in user is allowed to read or delete any resource.

---

## Where This Shows Up

Every protected endpoint in your Task API first authenticates the caller (who are you?) and then authorizes the action (may you touch this task?).

---

## Try It

Trace what HTTP status code should be returned when:
1. A visitor with no cookie requests `GET /tasks/1`. (`401`)
2. Logged-in User B requests `DELETE /tasks/1` owned by User A. (`403`)

---

## What You Need to Understand

- Identity, authentication, and authorization are distinct steps.
- Authentication (`401`) happens before authorization (`403`).

---

## Checkpoint

1. What question does each of Identity, Authentication, and Authorization answer?
2. Why can an authenticated user still receive `403 Forbidden`?
