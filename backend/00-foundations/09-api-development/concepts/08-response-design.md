# Response Design

*`00-foundations/09-api-development/concepts/08-response-design.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

When a request succeeds, what should the server send back—and why shouldn't you just dump raw database rows to the client?

---

## A Response Is a Designed Interface

Consider a clean JSON response for `GET /tasks/12`:

```json
{
  "id": 12,
  "title": "Learn SQL",
  "completed": false,
  "priority": "medium",
  "project_id": 8,
  "created_at": "2026-12-01T10:30:00Z"
}
```

An API response is not simply whatever happens to come out of a `SELECT *` query. It is a deliberate shape designed for the client.

---

## Key Principles of Response Design

### 1. Consistent Field Names
Pick one naming convention—such as `snake_case` (`created_at`, `project_id`)—and use it across every endpoint. Do not return `createdAt` in `/users` and `created_at` in `/tasks`.

### 2. Appropriate Data Types
In SQLite, booleans are often stored as `0` and `1`. In your JSON response, convert `0`/`1` into real JSON booleans (`false`/`true`) so clients do not have to guess.

### 3. Representing Missing Values
When an optional field has no value (such as `due_date` or `project_id`), represent it consistently—for example, `"due_date": null` rather than sometimes omitting the key and sometimes returning `""`.

### 4. Hiding Internal Details
Never expose internal-only columns such as `password_hash`, internal database flags, or raw SQLite row metadata. Only return what the client needs.

### 5. Consistent Collection Shapes
When returning a list of items, be consistent about the wrapper structure:

```json
{
  "items": [
    { "id": 12, "title": "Learn SQL", "completed": false }
  ],
  "total": 1
}
```

Using an object envelope for collections makes it easy to add pagination metadata (`total`, `limit`, `offset`) later without breaking clients.

---

## Where This Shows Up

In `05-databases`, `sqlite3` returns tuples by default unless you configure `row_factory = sqlite3.Row` and map rows into clean dictionaries. Formatting that dictionary in one helper function keeps every response for a resource identical.

---

## Try It

A database row for a user is `(5, "ada", "ada@example.com", "pbkdf2:sha256:...", 1, "2026-10-01 09:00:00")`.
Write the JSON response object you would actually return from `GET /users/5`.

---

## What You Need to Understand

- API responses are a designed interface, not raw database dumps.
- Use consistent field naming, proper JSON types, and explicit `null` handling.
- Exclude sensitive or internal-only fields like `password_hash`.
- Use a consistent serializer/helper so every endpoint returning a resource uses the same shape.

---

## Checkpoint

1. Why should a SQLite boolean (`0`/`1`) be converted to `false`/`true` in JSON?
2. Why shouldn't you return `SELECT *` directly to API clients?
3. What is the benefit of wrapping a collection response in an object like `{"items": [...], "total": ...}`?
