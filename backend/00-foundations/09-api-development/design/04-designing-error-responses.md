# Design Task 04: Designing Error Responses

*`00-foundations/09-api-development/design/04-designing-error-responses.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Clients will inevitably send invalid requests, ask for missing books, or try to borrow a book that is already checked out. Design how your Library API communicates every failure.

---

## Your Task

Define a **single standard error envelope** for your Library API:

```json
{
  "error": {
    "code": "...",
    "message": "...",
    "details": {}
  }
}
```

Then write out the exact **HTTP status code**, **`error.code`**, **`error.message`**, and **`error.details`** for each of these 6 failure cases:

1. **Malformed JSON:** Client sends `POST /books` with broken JSON syntax.
2. **Validation failure:** Client sends `POST /books` with an empty `title` and `published_year: -100`.
3. **Missing resource:** Client sends `GET /books/999` and book `999` does not exist.
4. **Missing related resource:** Client sends `POST /books` with `author_id: 999` where author `999` does not exist.
5. **Business conflict:** Client sends `POST /loans` for a book that currently has no available copies (`available: false`), or `POST /borrowers` with an email that is already registered.
6. **Invalid query parameter:** Client sends `GET /books?limit=-5` or `GET /books?sort=invalid_field`.

---

## Design Questions

1. For case #4 (missing `author_id` when creating a book), did you choose `400 Bad Request`, `404 Not Found`, or `422`? Why?
2. For case #5 (book already loaned / duplicate email), why is `409 Conflict` more informative than `400 Bad Request`?
3. What should the server return if an unexpected database error occurs (`500`), and what should it *never* include in that response?
