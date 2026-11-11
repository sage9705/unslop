# Refactoring Existing Code

*`00-foundations/10-application-architecture/concepts/13-refactoring-existing-code.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How do you reorganize a messy single-file application without breaking what already works?

---

## What Refactoring Actually Means

**Refactoring** is improving the internal structure of code **without changing its external behavior**.

If `POST /tasks` returned `201 Created` with `{"id": 1, "title": "Read", "completed": false}` before refactoring, it must return the exact same status code and JSON after refactoring.

Refactoring is *not* rewriting everything from scratch in a different style. It is making small, deliberate structural improvements while keeping the app working at every step.

---

## A Safe Refactoring Workflow

1. **Verify current behavior first:** Run a quick set of `curl` requests (or script) to record what the endpoints currently return.
2. **Make one small change at a time:**
   - First, extract duplicated validation into a helper function.
   - Next, move SQL queries into a `data_access.py` module.
   - Next, move business rules into `services.py`.
3. **Re-verify after each step:** Run your `curl` checks after every move. If something breaks, you know the exact small edit that caused it.

---

## Common Refactoring Moves

- **Identify duplicated logic** and extract one shared function.
- **Extract long functions** into smaller, single-purpose helpers.
- **Move responsibilities into cohesive modules** (`routes.py`, `services.py`, `data_access.py`).
- **Remove circular or unnecessary dependencies.**

---

## Where This Shows Up

In `projects/01-refactor-task-management-api/`, you will refactor a working single-file Task Management API step by step while preserving every endpoint and response.

---

## Try It

Look at `debugging/06-refactoring-breaks-existing-behavior/` to see what happens when a refactoring accidentally changes external behavior—and how to catch it.

---

## What You Need to Understand

- Refactoring improves internal structure while preserving external behavior.
- Work in small steps and verify behavior after each step.
- Never refactor and add new features at the exact same time—keep them separate so bugs are easy to isolate.

---

## Checkpoint

1. What is the difference between refactoring and rewriting?
2. Why should you verify behavior after every small refactoring step instead of moving all files at once?
