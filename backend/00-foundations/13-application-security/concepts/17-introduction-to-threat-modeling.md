# Introduction to Threat Modeling

*`00-foundations/13-application-security/concepts/17-introduction-to-threat-modeling.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you build the habit of spotting security risks *before* you ship vulnerable code?

---

## A Simple Five-Step Threat Model

You don't need an enterprise framework to threat-model a feature. Ask five practical questions:

1. **What needs protecting?** (User emails, password hashes, private projects/tasks, API availability.)
2. **Who or what might threaten it?** (Malicious users, automated bots, curious users changing URL IDs.)
3. **How can the application be reached?** (All HTTP endpoints, query params, JSON bodies, config/Git.)
4. **What could go wrong?** (SQL injection in search, IDOR on `/tasks/45`, leaked stack trace on `500`, brute-force on login.)
5. **How do we reduce the risk?** (Parameterized SQL, ownership checks, safe error boundaries, rate limiting.)

---

## Where This Shows Up

In `design/04-basic-threat-modeling.md`, you will walk through these exact five steps for the Task Management API.

---

## Try It

Pick a new feature—like "upload a file attachment to a task"—and run through the 5 questions.

---

## What You Need to Understand

- Threat modeling is thinking through what you're protecting, how it can be abused, and how to mitigate it *before* writing code.

---

## Checkpoint

1. List the five questions of a basic threat model.
2. Why is it cheaper to threat-model during design than to patch vulnerabilities after launch?
