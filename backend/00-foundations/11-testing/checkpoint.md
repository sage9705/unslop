# Testing & Quality Assurance Checkpoint

*`00-foundations/11-testing/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, go back to the relevant file in `concepts/` or `tools/` and spend more time there.

The bar is simple: you should be able to design and write unit, integration, and API tests with proper isolation, test both happy paths and negative/edge cases, guard against regressions, and explain what each test actually proves.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first:

1. Why do applications need tests?
2. What is the difference between manual and automated testing?
3. What is an assertion?
4. What makes a good test case (including AAA structure)?
5. What is the difference between a unit test and an integration test?
6. What is API testing?
7. Why should tests be isolated?
8. What are fixtures?
9. What is regression testing?
10. What is mocking (and when should you avoid it)?
11. What does code coverage measure?
12. Why doesn't high test coverage guarantee correctness?

---

## Part 2: Build a Complete Test Suite

Take an existing Task Management API (or start from `exercises/08-find-missing-test-cases/` / your refactored project from `10-application-architecture`).

Independently:

1. **Inspect the application** and list every important behavior (valid and invalid).
2. **Write unit tests** for validation rules and business logic.
3. **Write database integration tests** using an isolated `:memory:` SQLite database (`PRAGMA foreign_keys = ON`).
4. **Write API tests** against a real `HTTPServer` on `("localhost", 0)` checking status codes, headers, and JSON bodies.
5. **Test invalid inputs and error cases** (`400`, `404`, `409`).
6. **Introduce and reproduce a regression:** deliberately break one rule, watch a test fail, then write a dedicated regression test and fix the bug.
7. **Run the complete test suite** with `python -m unittest discover -s tests -v` and confirm every test passes repeatedly in any order.

---

## Part 3: Explain Your Suite

Close your editor. Explain from memory:
- What each layer of your test suite (`unit`, `integration`, `api`) checks.
- What kinds of failures each layer can catch—and what each layer cannot catch on its own.

---

## What's Next

Now that you can detect when something goes wrong, you're ready for `12-error-handling-and-reliability`—learning how applications handle expected and unexpected failures gracefully, clean up resources, roll back failed transactions, and avoid leaving data in an inconsistent state.
