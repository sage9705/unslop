# Design Task 01: Modeling Resources

*`00-foundations/09-api-development/design/01-modeling-resources.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

You are designing an API for a **Neighborhood Library Application**. Do not write any Python code or HTTP routes yet. Start by modeling the domain.

The library needs to:
- Track books in its catalog (title, ISBN, publication year, available copies).
- Track authors (name, bio, country) — a book has an author.
- Track borrowers / library members (name, email, membership date).
- Track loans (which borrower checked out which book, when it was borrowed, when it is due, and when it was returned).

---

## Your Task

On paper or in a Markdown file, complete the following steps:

1. **Identify the core resources** (as plural nouns).
   - Start with `books`, `authors`, `borrowers`, and `loans`.
   - Are there any other resources, or should anything stay internal?

2. **Define the attributes** for each resource.
   - List 4–6 fields per resource with their expected types (`integer`, `string`, `boolean`, `datetime`, or `null`).
   - Example for `books`: `id` (integer), `title` (string), `isbn` (string), `published_year` (integer), `author_id` (integer), `available` (boolean).

3. **Map the relationships** between resources.
   - Which resource belongs to which?
   - Draw a simple tree or relationship diagram:
     ```
     Authors ──< Books ──< Loans >── Borrowers
     ```

4. **Identify what NOT to expose.**
   - Suppose the database stores `internal_notes` on borrowers or `staff_password_hash`. Decide what stays hidden from the API.

---

## Questions to Answer Before Moving On

- Why is `loans` its own resource instead of just a boolean `is_borrowed` on a book?
- Should `borrowers` expose a borrower's home address or phone number on a public list endpoint, or only the fields clients actually need?

---

## Next Step

Once your resources and relationships are clear, move to [`02-designing-endpoints.md`](./02-designing-endpoints.md).
