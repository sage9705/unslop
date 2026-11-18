# Why Testing Matters

*`00-foundations/11-testing/concepts/01-why-testing-matters.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

A function works today. You modify it tomorrow. How do you know your change didn't break something that used to work?

---

## Why We Write Tests

Without tests, every change feels risky. You edit one function, manually check one endpoint, and *hope* nothing else broke.

Automated tests give you:
1. **Early bug detection:** Catch when actual behavior differs from expected behavior immediately, not after deployment.
2. **Regression protection:** Ensure fixed bugs stay fixed and old features keep working.
3. **Confidence to change code:** Refactoring (`10-application-architecture`) is safe when a test suite verifies behavior in seconds.
4. **Executable documentation:** Tests show concrete examples of how functions and endpoints are meant to be used.

Testing does not replace understanding your code or debugging. It gives you a fast, repeatable way to verify your assumptions.

---

## Where This Shows Up

In `10-application-architecture`, we insisted on verifying behavior after every refactoring step. Automated tests make that verification a single command instead of 15 manual `curl` calls.

---

## Try It

Think about a bug you fixed in an earlier exercise. If someone edited that file next month, how would they know not to reintroduce the same bug?

---

## What You Need to Understand

- Tests verify that actual behavior matches expected behavior.
- They prevent regressions, make refactoring safer, and document how code works.

---

## Checkpoint

1. How do tests make refactoring safer?
2. Why doesn't a passing test suite replace understanding your code?
