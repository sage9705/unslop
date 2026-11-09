# API Development Checkpoint

*`00-foundations/09-api-development/checkpoint.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## What This Is

This isn't a test anyone grades. Run it on yourself, honestly, before moving on. If something feels shaky, that's useful information—go back to the relevant file in `concepts/` or `design/` and spend more time there.

The bar is simple: you should be able to design a clean, resource-oriented API from a problem description, implement it with validation and consistent error handling, support pagination/filtering/relationships, and explain every design choice you made.

---

## Part 1: Explain

Answer these in your own words, out loud or in writing, without looking anything up first:

1. What is an API?
2. What is a resource?
3. Why are resource identifiers useful?
4. What does REST mean at a practical level?
5. Why should endpoints be consistent?
6. How do HTTP methods relate to application operations?
7. Why must incoming data be validated?
8. What makes a useful error response?
9. Why do APIs need pagination?
10. What is the difference between filtering and sorting?
11. What is an API contract?
12. Why can changing an API break its consumers?

---

## Part 2: Build Something New

Every exercise so far focused on one piece at a time. This one puts all of them together on a new domain.

**The problem:** Build an API for managing a collection of **books**, **authors**, and **borrowers** (a small library catalog and lending system).

### What You Need to Do Independently

1. **Identify the resources** (`authors`, `books`, `borrowers`, and optionally `loans`).
2. **Design their relationships** (e.g., an author has many books; a borrower can borrow books) and enforce them with SQLite foreign keys (`PRAGMA foreign_keys = ON`).
3. **Define the endpoints** using consistent resource-oriented URLs.
4. **Choose appropriate HTTP methods** (`GET`, `POST`, `PATCH`, `DELETE`) and status codes (`200`, `201`, `204`, `400`, `404`, `405`, `409`).
5. **Design request and response structures** with consistent field names (`snake_case`), proper JSON types, and no leaked internal fields.
6. **Implement validation** for malformed JSON, missing required fields, wrong types, string lengths, and invalid ranges/values.
7. **Implement consistent error handling** using a single `{"error": {"code": ..., "message": ..., "details": ...}}` envelope.
8. **Support pagination and filtering** on `GET /books` (e.g., `limit`, `offset`, `author_id`, `available`, `sort`).
9. **Document the API** with a brief `README.md` or `openapi.yaml` describing the endpoints and example payloads.

### Verify Your Work

- Start your server and test every endpoint with `curl -i`.
- Verify that creating a book for a non-existent `author_id` returns `404` (or `400`) and does not create an orphan record.
- Verify that invalid JSON and invalid fields return `400` with helpful `details`.
- Verify that `GET /books?limit=5&offset=0` returns items and pagination metadata (`total`, `has_next`).

---

## Part 3: Explain Your Design

Close your editor. Without looking at your code, explain *why* you made your key design decisions:

- Why you chose your URL structure for nested vs. top-level resources.
- How you chose which fields are required vs. optional.
- How your error responses help a client recover from mistakes.
- What would be a breaking change vs. a non-breaking change if you updated this API later.

---

## What's Next

Once this feels solid, you're ready for `10-application-architecture`. As your APIs grow in endpoints and business rules, you'll learn how to structure handlers, services, and data-access layers so the codebase stays easy to understand and change.
