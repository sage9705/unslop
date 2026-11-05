# Design Task 03: Designing Request and Response Structures

*`00-foundations/09-api-development/design/03-designing-request-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

You have your Library API resources and endpoints. Now define the exact JSON contracts—what clients send in, and what the server sends back.

---

## Your Task

For each endpoint below, write out:
- **Request body** (if applicable), noting required vs. optional fields and types.
- **Success status code**.
- **Response body** with realistic example values.

### 1. Create a Book (`POST /books`)
- What fields must the client send (`title`, `isbn`, `author_id`, `published_year`)?
- What fields should the server generate (`id`, `available`, `created_at`)?
- Should `POST /books` return `200` or `201`?

### 2. List Books (`GET /books?limit=20&offset=0`)
- Design the collection wrapper object (`items`, `pagination` with `limit`, `offset`, `total`, `has_next`).
- Decide whether `author` is returned as `author_id: 3` or an embedded object `{"id": 3, "name": "..."}` and keep it consistent.

### 3. Update a Book (`PATCH /books/{id}`)
- Show an example where the client only updates `title` or `published_year`.
- What should happen to the fields the client did *not* send?

### 4. Borrow a Book (`POST /loans`)
- What does the client send (`book_id`, `borrower_id`, optional `due_date`)?
- What does the server compute and return (`id`, `borrowed_at`, `due_date`, `returned_at: null`)?

### 5. Return a Book (`PATCH /loans/{id}`)
- How is `returned_at` represented before and after returning? (`null` vs. ISO-8601 timestamp).

---

## Consistency Check

- Do all timestamps use the same format (e.g., ISO-8601 UTC `"2026-12-01T10:30:00Z"`)?
- Do all field names use the same casing (`snake_case`)?
- Are booleans real JSON `true`/`false` rather than `1`/`0` or `"yes"`/`"no"`?

---

## Next Step

Once your happy-path contracts are defined, move to [`04-designing-error-responses.md`](./04-designing-error-responses.md).
