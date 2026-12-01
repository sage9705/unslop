# Understanding Failures

*`00-foundations/12-error-handling-reliability/concepts/01-understanding-failures.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

Why do well-written applications still fail, and what does it mean to build a "reliable" one?

---

## Failures Are Normal

Every real-world application encounters failures:
- A client sends an empty task title or malformed JSON.
- A requested task ID does not exist.
- A config file is missing or unreadable.
- A database constraint rejects a duplicate email.
- An external service times out or returns `503`.

Different failures have different causes and require different responses.

> A reliable application is not one that never encounters errors. It is one that handles failures deliberately.

---

## What Happens Without Deliberate Failure Handling

- The server crashes on the first bad request.
- Half-finished database writes corrupt data.
- Stack traces and SQL queries leak to users.
- Clients get `200 OK` when an operation actually failed.

---

## Where This Shows Up

Throughout `12-error-handling-reliability`, you will build habits for recognizing what can fail at each boundary and responding safely.

---

## Try It

List 4 things that can fail during a single `POST /projects/1/tasks` request.

---

## What You Need to Understand

- Failures are inevitable in software; reliability comes from handling them deliberately.
- Different failures require different responses (reject, roll back, retry, or fail fast).

---

## Checkpoint

1. Why is "preventing all errors" an unrealistic goal?
2. What distinguishes a reliable application from a fragile one?
