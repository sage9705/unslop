# Exercise 04: Validate Request Data

*`00-foundations/09-api-development/exercises/04-validate-request-data/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Your `/notes` or `/tasks` server currently crashes or saves garbage if a client sends invalid data. Add boundary validation.

## What You Need to Build

Update your `server.py` (or start from `examples/03-request-validation/server.py`) so `POST /tasks` and `PATCH /tasks/<id>` enforce:

1. Body must be valid JSON and a JSON object (`dict`).
2. `title` is required on `POST`, must be a `str`, non-empty after `.strip()`, and at most `120` characters.
3. `priority` (optional on `POST`, defaults to `"medium"`) must be `"low"`, `"medium"`, or `"high"`.
4. `completed` (optional on `POST`, defaults to `false`) must be a `bool` (not `"true"`, `1`, or `"maybe"`).
5. On `PATCH`, at least one valid updatable field must be present.

## Concepts You'll Need

- [`07-request-validation.md`](../../concepts/07-request-validation.md)

## Verify

Send each invalid payload and confirm all return `400`:
- Broken JSON: `{"title":`
- Empty title: `{"title": "   "}`
- Bad priority: `{"title": "Test", "priority": "critical"}`
- String boolean: `{"title": "Test", "completed": "true"}`
