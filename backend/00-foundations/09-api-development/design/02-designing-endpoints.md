# Design Task 02: Designing Endpoints

*`00-foundations/09-api-development/design/02-designing-endpoints.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Now take the **Neighborhood Library** resources from [`01-modeling-resources.md`](./01-modeling-resources.md) (`books`, `authors`, `borrowers`, `loans`) and design the HTTP endpoints.

---

## Your Task

Build an endpoint table with three columns: **Method**, **Endpoint**, and **Responsibility**.

Cover these use cases:

1. **Authors:**
   - List all authors
   - Retrieve one author
   - Create an author
   - List all books written by a specific author

2. **Books:**
   - List books (with optional filtering by availability or author, and pagination)
   - Retrieve one book
   - Add a new book
   - Update a book's details
   - Remove a book

3. **Borrowers:**
   - Register a borrower
   - List borrowers
   - Retrieve one borrower

4. **Loans:**
   - Borrow a book (create a loan)
   - List loans (with optional filtering by active/returned)
   - Return a book (update a loan's `returned_at` timestamp)
   - List all loans for a specific borrower

---

## Design Decisions to Make

1. **Nested vs. top-level:**
   - Should "list all books by author 3" be `GET /authors/3/books` or `GET /books?author_id=3` (or both)?
   - Should "return a book" be `PATCH /loans/15` or `POST /loans/15/return`? Explain your choice.

2. **Consistency check:**
   - Are all collection names plural?
   - Are there any verbs like `/getBooks` or `/borrowBook` in your URLs? If so, replace them with resource-oriented paths and HTTP methods.

---

## Next Step

Once your endpoint table is complete, move to [`03-designing-request-responses.md`](./03-designing-request-responses.md).
