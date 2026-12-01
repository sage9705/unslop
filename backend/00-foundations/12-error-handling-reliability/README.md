# 12 - Error Handling & Reliability

*`00-foundations/12-error-handling-reliability/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

So far, you have built an API, connected it to a database, organized its internal components, and written tests for its behavior.

Now we address what happens when things go wrong in production:

> **What happens when something goes wrong, and how should an application respond without crashing unexpectedly, losing data, or leaving things in an inconsistent state?**

Normally, creating a task through an API looks like this:

```
Client sends request
        |
        v
API receives request
        |
        v
Validate input
        |
        v
Create task
        |
        v
Save to database
        |
        v
Return successful response
```

But real applications encounter invalid requests, missing records, full or locked databases, unclosed resources, and unresponsive external services.

Notice the distinction from `11-testing`:
- **Testing** helps you discover failures.
- **Error handling** determines how your application responds to failures.
- **Reliability** is about making the application behave predictably even when things go wrong.

---

## The Central Mental Model

```
                 INCOMING REQUEST
                         |
                         v
                 APPLICATION LOGIC
                         |
              +----------+----------+
              |          |          |
              v          v          v
           Success   Expected    Unexpected
                      Failure      Failure
              |          |          |
              v          v          v
           Continue   Handle      Investigate
              |       Safely      and Report
              |          |          |
              v          v          v
                APPROPRIATE RESPONSE
```

The purpose of error handling is not to prevent every failure. It is to make failures **understandable, controlled, and safe**.

---

## Prerequisites

Before starting, you should have completed:
- `01-programming` (functions, exceptions)
- `03-files-and-data` (files, JSON)
- `05-databases` (SQL, transactions)
- `06-first-server` (HTTP handlers)
- `08-http-deep-dive` (HTTP status codes)
- `09-api-development` (validation, API error responses)
- `10-application-architecture` (layer boundaries)
- `11-testing` (verifying failure cases)

---

## What You'll Understand

- Why applications fail and the difference between errors and exceptions.
- Expected vs. unexpected failures.
- How exceptions propagate through call stacks and where error boundaries belong.
- How to catch specific exceptions without hiding bugs.
- How to return safe, consistent HTTP error responses.
- How database transactions and rollback protect data consistency.
- Why resources (files, connections) must be cleaned up with `with`.
- How to log diagnostic errors without leaking secrets to clients.
- When retries and timeouts are safe—and when they cause duplicates.
- When to fail fast vs. recover or degrade gracefully.

---

## Learning Path

```mermaid
flowchart TD
    A[Understanding Failures] --> B[Errors and Exceptions]
    B --> C[Expected vs Unexpected Errors]
    C --> D[How Errors Propagate]
    D --> E[Catching and Handling Exceptions]
    E --> F[Validation and Error Handling]
    F --> G[Error Handling Boundaries]
    G --> H[HTTP Error Responses]
    H --> I[Database Failures and Rollback]
    I --> J[Resource Cleanup]
    J --> K[Error Logging]
    K --> L[Retries and Recovery]
    L --> M[Timeouts]
    M --> N[Safe Retries and Idempotency]
    N --> O[Fail Fast vs Recover]
    O --> P[Graceful Degradation]
```

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Area | Suggested time |
|---|---|
| Understanding failures and exceptions | 2 days |
| Error propagation and handling | 2 days |
| API error handling | 2 days |
| Database failures and resource cleanup | 2–3 days |
| Logging, retries, and recovery | 2–3 days |
| Project and checkpoint | 2–3 days |
| **Total** | **2–3 weeks** |

---

## How This Builds on Previous Folders

| Previous folder | What it contributes |
|---|---|
| `01-programming` | Exceptions and program execution |
| `02-terminal` | Running apps and inspecting failures |
| `03-files-and-data` | File errors and persistence |
| `04-git` | Tracking changes and recovering history |
| `05-databases` | Constraints and transactions |
| `06-first-server` | Server execution |
| `07-networking` | Communication failures |
| `08-http-deep-dive` | HTTP status codes and error responses |
| `09-api-development` | Validation and API error contracts |
| `10-application-architecture` | Layer responsibilities and error boundaries |
| `11-testing` | Reproducing failures and verifying fixes |
| `12-error-handling-reliability` | Designing controlled failure behavior |

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | 16 lessons from exceptions and propagation to rollback, logging, retries, and degradation |
| `examples/` | 8 runnable Python examples demonstrating each reliability pattern |
| `exercises/` | 9 hands-on exercises practicing safe failure handling and code review |
| `projects/` | Upgrading the Task Management API to handle failures, rollbacks, and retries safely |
| `debugging/` | 6 broken failure-handling scenarios (swallowed errors, leaked traces, unsafe retries) |
| `checkpoint.md` | Self-check questions and a failure-resilience practical challenge |

---

## Where This Leads

Now that your application validates input, handles errors, and protects its data from unexpected failures, the next folder is **`13-application-security`**:

> **What happens when someone deliberately sends malicious input, attempts to access another user's data, or tries to exploit weaknesses in the application?**
