# Test Doubles and Mocking

*`00-foundations/11-testing/concepts/13-test-doubles-and-mocking.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What if a function you want to test sends an email, calls an external payment API, or reads the system clock?

---

## Replacing External Dependencies in Tests

Suppose `register_user(conn, email, send_email)` sends a welcome email after inserting a user. You don't want `python -m unittest` to send 50 real emails every time you run tests.

A **test double** is a controlled substitute for a real dependency:

- **Stub:** Returns fixed, canned data (e.g., a clock function that always returns `"2026-12-01T10:00:00Z"`).
- **Fake:** A simpler working implementation (e.g., an in-memory dictionary or `:memory:` SQLite instead of a remote database).
- **Mock:** Records how it was called so you can assert on it (e.g., checking `send_email` was called once with `"ada@example.com"`).

```python
sent_emails = []

def fake_send_email(to, subject):
    sent_emails.append((to, subject))

# Pass fake_send_email into register_user(...) and assert len(sent_emails) == 1
```

---

## Don't Over-Mock

> Don't mock something merely because it exists. Use test doubles when controlling a dependency makes a test more useful or reliable.

For SQLite, a real `:memory:` database is fast and catches real SQL bugs—prefer that over mocking `conn.execute`. Reserve test doubles for slow, external, or non-deterministic dependencies (network APIs, emails, clocks).

---

## Where This Shows Up

In `10-application-architecture` (`examples/06-dependency-management/`), passing dependencies explicitly makes substituting a fake or stub trivial—even without complex mocking libraries.

---

## Try It

Write a 3-line stub function `fixed_now()` that returns `"2026-12-01T12:00:00Z"` and think about why it makes testing `created_at` deterministic.

---

## What You Need to Understand

- Stubs return canned values, fakes provide lightweight working substitutes, and mocks record calls.
- Prefer real `:memory:` SQLite for database tests; use test doubles for external or non-deterministic dependencies.

---

## Checkpoint

1. What is the difference between a stub, a fake, and a mock?
2. Why is `:memory:` SQLite usually better than mocking `conn.execute()`?
