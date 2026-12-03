# Why Application Security Matters

*`00-foundations/13-application-security/concepts/01-why-application-security-matters.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

What if the person using your application does not have good intentions?

---

## Three Core Security Objectives

Applications receive data from browsers, mobile apps, and external services. Any input or operation can become a risk if we assume every user is friendly.

Security rests on three practical goals:
1. **Confidentiality:** Information should only be accessible to authorized parties (User B cannot read User A's private tasks).
2. **Integrity:** Information should not be modified improperly (a client cannot alter someone else's project or tamper with SQL queries).
3. **Availability:** Authorized users can use the application when needed (one abusive client cannot flood the server and lock everyone else out).

---

## Where This Shows Up

Every endpoint in the Task Management API touches at least one of these three goals: `GET` protects confidentiality, `POST`/`PATCH`/`DELETE` protect integrity, and rate limits protect availability.

---

## Try It

Pick one endpoint in your Task API (`GET /projects/1/tasks` or `DELETE /tasks/5`) and state what confidentiality, integrity, and availability mean for it.

---

## What You Need to Understand

- Security assumes some users may act maliciously, not just accidentally.
- Confidentiality, integrity, and availability are the three core security goals.

---

## Checkpoint

1. What is the difference between confidentiality and integrity?
2. Give a concrete example of an availability failure in a web API.
