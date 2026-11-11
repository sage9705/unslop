# Design Task 05: Refactoring Without Changing Behavior

*`00-foundations/10-application-architecture/design/05-refactoring-without-changing-behavior.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

You have a working single-file `app.py` with 5 endpoints (`GET /tasks`, `GET /tasks/{id}`, `POST /tasks`, `PATCH /tasks/{id}`, `DELETE /tasks/{id}`). You want to split it into `main.py`, `routes.py`, `services.py`, and `data_access.py`.

---

## Your Task

Write a **step-by-step refactoring plan** of 4–5 small steps where the application still runs and passes `curl` checks after *every* step:

1. **Step 0 (Baseline):** What `curl` commands will you run before touching any code?
2. **Step 1:** What is the first responsibility you extract (e.g., validation or data access), and how do you verify nothing changed?
3. **Step 2:** What do you extract next?
4. **Step 3:** How do you split HTTP routing from `main.py` startup?
5. **Final check:** How do you confirm external API behavior (status codes, headers, JSON keys, error formats) is 100% identical to Step 0?
