# Request Validation

*`00-foundations/09-api-development/concepts/07-request-validation.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when a client sends information that your application cannot use?

---

## Valid JSON Is Not Valid Application Data

Suppose a client sends a `POST /tasks` request with this body:

```json
{
  "title": "",
  "priority": "extremely high",
  "completed": "maybe"
}
```

This is **syntactically valid JSON**—`json.loads()` in Python will parse it without raising an error.

Yet it is **invalid application data**:
- `title` is empty.
- `priority` is `"extremely high"`, which is not one of the allowed values (`low`, `medium`, `high`).
- `completed` is a string `"maybe"` instead of a boolean (`true` or `false`).

You saw this distinction in `03-files-and-data`: parsing syntax is step one; validating meaning and rules is step two.

---

## What Request Validation Checks

When data enters your API, validate it before touching your business logic or database:

1. **Syntactic validity:** Is the body valid JSON? Is it a JSON object (dictionary) rather than a list or number?
2. **Required fields:** Is `title` present when creating a task?
3. **Optional fields:** If `description` is omitted, does it default safely?
4. **Expected data types:** Is `completed` a `bool` (`isinstance(val, bool)`), not a string or integer? Is `project_id` an `int`?
5. **String length:** Is `title` non-empty after stripping whitespace, and within a maximum length (e.g., 1 to 200 characters)?
6. **Allowed values (enums):** Is `priority` one of `{"low", "medium", "high"}`?
7. **Range restrictions:** Is `limit` between `1` and `100`?
8. **Invalid formats:** Is `email` shaped like an email address? Is `due_date` a valid ISO-8601 date?

---

## Validate at the Boundary

Never trust client input. A client might have a bug, send an outdated format, or be testing your API with bad data.

If you skip validation:
- Empty titles end up in the database.
- Type mismatches crash your server with a `500 Internal Server Error` instead of returning a helpful `400 Bad Request`.
- Bad values corrupt downstream logic.

---

## Where This Shows Up

In `examples/03-request-validation/server.py`, you will see how a Python handler checks JSON syntax, types, required fields, string lengths, and allowed values before saving anything.

---

## Try It

Look at this `POST /users` payload and list every validation problem you can spot:

```json
{
  "name": "   ",
  "email": "not-an-email",
  "age": -5
}
```

---

## What You Need to Understand

- Syntactically valid JSON can still contain invalid application data.
- Validation checks required/optional fields, data types, string lengths, allowed values, ranges, and formats.
- Validation happens at the API boundary before business logic or database writes.
- Invalid client input should return `400 Bad Request` (or `422`), never `500`.

---

## Checkpoint

1. What is the difference between malformed JSON and invalid application data?
2. Name five things request validation should check on an incoming JSON body.
3. Why should validation happen before running database queries?
