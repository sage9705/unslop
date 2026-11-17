# Application Architecture Checkpoint

*`00-foundations/10-application-architecture/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, go back to the relevant file in `concepts/` or `design/` and spend more time there.

The bar is simple: you should be able to take a growing, single-file API, identify its responsibilities, separate them into cohesive modules with one-way dependencies, preserve external behavior while refactoring, and explain every structural decision.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first:

1. Why does application architecture matter as a codebase grows?
2. What is separation of concerns?
3. What is a module?
4. What is the responsibility of a route handler?
5. What is business logic?
6. Why separate data access from business logic and route handlers?
7. What is a dependency, and what direction should dependencies flow in a layered app?
8. What is cohesion?
9. What is coupling?
10. What is refactoring?
11. Why should refactoring preserve existing behavior?

---

## Part 2: Refactor Something Real

Take a small single-file API (such as `examples/01-single-file-application/app.py`, or your single-file Library API from the `09-api-development` checkpoint).

Independently:

1. **Identify the different responsibilities** (HTTP parsing/formatting, validation, business rules, SQLite data access).
2. **Propose module boundaries** on paper before moving code.
3. **Record baseline `curl` outputs** for every endpoint (success and error cases).
4. **Reorganize the application** into cohesive modules (`main.py`, `routes.py`, `validation.py`, `services.py`, `data_access.py`).
5. **Move business logic out of the request handlers** so it has zero `http.server` imports.
6. **Separate database operations** into `data_access.py` returning plain Python dicts.
7. **Check dependencies** to ensure there are no circular imports or upward imports.
8. **Verify** with your baseline `curl` commands that every status code, header, and JSON body behaves identically to before.

---

## Part 3: Explain Your Decisions

Close your editor. Explain from memory:
- Why each module in your refactored app exists.
- Which direction imports flow between your modules.
- How you know your refactoring did not break external behavior.

---

## What's Next

Now that your application has clear responsibilities and module boundaries, you are ready for **Testing and Quality Assurance**—writing unit tests for your business logic, integration tests for your API endpoints, and regression tests that protect your code as it evolves.
