# Manual vs. Automated Testing

*`00-foundations/11-testing/concepts/02-manual-vs-automated-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

You already test your servers with `curl` and browser DevTools. How does automated testing differ from manual testing?

---

## Comparing the Two

```
MANUAL TESTING

Run application
      |
      v
Create a task (curl / browser)
      |
      v
Inspect the result with your eyes
      |
      v
Decide whether it worked
```

```
AUTOMATED TESTING

Run test suite (python -m unittest)
      |
      v
Execute predefined test cases
      |
      v
Compare actual and expected results
      |
      v
Report passes and failures
```

---

## When Each Makes Sense

- **Manual testing** is great for exploratory checks, inspecting visual layout, or trying out a brand-new endpoint for the first time.
- **Automated testing** shines whenever behavior must be checked **repeatedly**—after every edit, every bug fix, and every refactoring. Humans get tired and skip edge cases; a test suite checks all 40 cases in under a second every time.

---

## Where This Shows Up

Instead of typing 10 `curl` commands every time you edit `services.py`, you run `python -m unittest` once and get an immediate report.

---

## Try It

Run `python -m unittest` inside `examples/01-testing-a-function/` to see an automated test run and report its result.

---

## What You Need to Understand

- Manual testing relies on a human running and inspecting the app; automated testing runs predefined checks in code.
- Automated tests are fast, repeatable, and don't skip edge cases when you're in a hurry.

---

## Checkpoint

1. Give one strength of manual testing and two strengths of automated testing.
2. Why is manual testing alone unreliable as an application grows?
