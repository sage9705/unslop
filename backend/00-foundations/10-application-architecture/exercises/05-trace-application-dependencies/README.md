# Exercise 05: Trace Application Dependencies

*`00-foundations/10-application-architecture/exercises/05-trace-application-dependencies/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

As modules multiply, accidental upward or circular imports can sneak into a codebase.

## What You Need to Do

1. Inspect `examples/05-layered-application/src/` and `examples/06-dependency-management/src/`.
2. List every `import` statement in every file and draw the dependency graph (`A -> B`).
3. Verify:
   - Does `data_access.py` import `services.py` or `routes.py`?
   - Does `services.py` import `routes.py`?
   - Are there any cycles?
4. Explain what happens if `data_access.py` imports `services.py` to call a validation helper.

## Concepts You'll Need

- [`09-dependencies-and-dependency-direction.md`](../../concepts/09-dependencies-and-dependency-direction.md)
- [`12-the-request-lifecycle.md`](../../concepts/12-the-request-lifecycle.md)
