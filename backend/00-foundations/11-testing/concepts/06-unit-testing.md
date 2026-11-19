# Unit Testing

*`00-foundations/11-testing/concepts/06-unit-testing.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you test small pieces of your application quickly without needing a running HTTP server or database?

---

## Testing Small Units of Behavior

**Unit testing** focuses on small, isolated units of code—usually individual functions or methods:

```
Task Application
│
├── validate_title()
├── validate_priority()
├── format_task()
└── parse_pagination()
```

Because these functions live in separated modules (`10-application-architecture`), you can call them directly in Python:
- Test **normal inputs** (`validate_priority("high")`).
- Test **invalid inputs** (`validate_priority("urgent")`).
- Test **boundary cases** (a 200-character title vs. a 201-character title).

---

## Why Start with `unittest`

Python includes `unittest` in its standard library—nothing to install. Learning `unittest` first teaches the core concepts (`TestCase`, assertions, test runners) before introducing convenience tools like `pytest`.

---

## Where This Shows Up

In `examples/02-testing-validation/test_validation.py`, unit tests check validation rules in milliseconds with zero network or database overhead.

---

## Try It

Run `python -m unittest` in `examples/02-testing-validation/`. Notice how fast the suite finishes.

---

## What You Need to Understand

- Unit tests verify small, isolated functions (normal inputs, invalid inputs, boundaries).
- Good application architecture makes unit testing easy because business and validation functions don't depend on HTTP.

---

## Checkpoint

1. What is the scope of a unit test?
2. Why are unit tests typically much faster than API tests?
