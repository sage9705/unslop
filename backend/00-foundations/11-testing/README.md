# 11 - Testing & Quality Assurance

*`00-foundations/11-testing/`, part of [Unslop](https://github.com/sage9705/unslop)*

## Overview

By this point, you have built an API, connected it to a database, and organized it into modules with clear responsibilities.

Now comes an essential engineering question:

> **How do I know my application is behaving correctly, and how can I make changes without accidentally breaking something that already works?**

Imagine your Task Management API has several operations:
- Create a task
- Update a task
- Mark a task as complete
- Delete a task
- Retrieve tasks belonging to a project

You manually test each one with `curl`. Everything looks good. Then you tweak the task validation rules, and suddenly task creation behaves differently—or an unrelated endpoint breaks without you noticing.

Automated testing solves this by turning manual checks into repeatable, runnable code.

---

## The Central Mental Model

A test describes something your application is expected to do and checks whether the actual result matches that expectation.

```
Input:           add(5, 3)
Expected result: 8
Actual result:   add(5, 3) produces 8
Outcome:         The test passes.
```

A passing test proves that the program behaved as expected **for that specific test case**. It does not prove the entire application is bug-free—which is why we test normal inputs, edge cases, errors, database interactions, and API endpoints.

---

## Prerequisites

Before starting, you should have completed:
- `01-programming` (functions, exceptions)
- `03-files-and-data` (structured data)
- `05-databases` (SQL, SQLite)
- `06-first-server` (HTTP servers)
- `09-api-development` (API contracts, status codes)
- `10-application-architecture` (separated modules and layers)

---

## What You'll Understand

- Why testing matters and how manual and automated testing differ.
- What makes a useful test and how assertions work.
- How to structure tests using Arrange, Act, Assert.
- How to write unit tests, integration tests, and API tests.
- Why test isolation and predictable test data (fixtures) matter.
- How to test edge cases, invalid inputs, and regressions.
- When to use simple test doubles (stubs, fakes, mocks).
- What code coverage measures—and what it does not.
- How to investigate failing tests without guessing.

---

## Learning Path

```mermaid
flowchart TD
    A[Why Testing Matters] --> B[Manual vs Automated Testing]
    B --> C[What Is a Test]
    C --> D[Assertions and Expected Results]
    D --> E[Structuring a Test]
    E --> F[Unit Testing]
    F --> G[Integration Testing]
    G --> H[API Testing]
    H --> I[Test Isolation]
    I --> J[Test Data and Fixtures]
    J --> K[Edge Cases and Negative Testing]
    K --> L[Regression Testing]
    L --> M[Test Doubles and Mocking]
    M --> N[Code Coverage]
    N --> O[Organizing a Test Suite]
```

---

## Suggested Pacing

Assuming 8–10 focused hours per week:

| Area | Suggested time |
|---|---|
| Testing fundamentals and assertions | 1–2 days |
| Unit testing | 2 days |
| Integration and database testing | 2–3 days |
| API testing | 2 days |
| Test isolation and test data | 1–2 days |
| Regression testing and test doubles | 2 days |
| Project and checkpoint | 2–3 days |
| **Total** | **2–3 weeks** |

---

## How This Builds on Previous Folders

| Previous folder | What it contributes |
|---|---|
| `01-programming` | Functions, logic, and program behavior |
| `02-terminal` | Running programs and test commands |
| `03-files-and-data` | Working with predictable test data |
| `04-git` | Tracking changes and maintaining project history |
| `05-databases` | Understanding database operations |
| `06-first-server` | Understanding server behavior |
| `07-networking` | Understanding client-server communication |
| `08-http-deep-dive` | Understanding requests, responses, and status codes |
| `09-api-development` | Understanding API contracts and expected behavior |
| `10-application-architecture` | Testing clearly separated application components |
| `11-testing` | Verifying that the application behaves as expected |

---

## How This Folder Is Organized

| Folder | What It's For |
|---|---|
| `concepts/` | 15 lessons from assertions and AAA structure to test suites and coverage |
| `tools/` | Practical guides for `unittest`, running tests, discovery, `pytest`, and coverage |
| `examples/` | 7 runnable Python examples using `unittest` |
| `exercises/` | 8 hands-on testing exercises from unit tests to finding missing test cases |
| `projects/` | Building a full test suite for the Task Management API |
| `debugging/` | 6 failing/flaky test scenarios to investigate and fix |
| `checkpoint.md` | Self-check questions and an end-to-end testing challenge |

---

## Where This Leads

Testing tells you **when** something goes wrong. The next step, `12-error-handling-and-reliability`, asks:

> **How should an application respond when something goes wrong, recover where possible, and avoid leaving its data in an inconsistent state?**
