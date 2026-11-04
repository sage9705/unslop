# API Versioning

*`00-foundations/09-api-development/concepts/17-api-versioning.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

What happens when you need to change an API after mobile apps and other services already depend on it?

---

## Breaking vs. Non-Breaking Changes

Not every change breaks existing clients:

**Non-breaking (backwards-compatible) changes:**
- Adding a new optional field to a request body
- Adding a new field to a JSON response (assuming clients ignore unknown fields)
- Adding a brand-new endpoint like `GET /projects`

**Breaking changes:**
- Renaming or removing a response field (`title` → `name`)
- Changing a field's type (`"12"` vs `12`)
- Making an optional request field required
- Changing a URL path or status code

If a mobile app is installed on 10,000 phones, you cannot force everyone to update their app the instant you deploy your server. A breaking change crashes those existing clients.

---

## Versioned Endpoints

When a breaking change is unavoidable, **API versioning** lets old and new contracts run side by side. The most common approach puts the major version in the URL path:

```
/api/v1/tasks
/api/v2/tasks
```

- Existing clients keep calling `/api/v1/tasks` and receive the `v1` format they expect.
- New clients adopt `/api/v2/tasks` to get the updated structure.

---

## Deprecation and Communication

Never delete `v1` overnight. When retiring an old version:

1. **Announce** the deprecation and migration guide to consumers well in advance.
2. **Communicate** via documentation and optionally response headers (such as `Deprecation` or `Sunset`).
3. **Give clients time** to migrate before turning off `v1`.

*(Advanced versioning strategies—like header-based versioning or long-term lifecycle policies—can wait until you work on larger production systems.)*

---

## Where This Shows Up

Many real-world APIs include `/v1/` or `/api/v1/` in their base URLs from day one so they have a clean path forward if `v2` is ever needed.

---

## Try It

Classify each change as **breaking** or **non-breaking**:

1. Adding `"tags": []` to the `GET /tasks/12` response.
2. Renaming `"completed"` to `"is_completed"` in `GET /tasks/12`.
3. Adding a new endpoint `GET /projects`.
4. Requiring `"due_date"` on `POST /tasks` when it used to be optional.

---

## What You Need to Understand

- Breaking changes (renaming fields, changing types, tightening requirements) break existing API consumers.
- Non-breaking changes (adding new endpoints or optional fields) are usually safe.
- URL versioning (`/api/v1/tasks`, `/api/v2/tasks`) allows old and new clients to coexist during transitions.
- Old versions should be deprecated with clear communication before removal.

---

## Checkpoint

1. Give two examples of a breaking API change and two examples of a non-breaking change.
2. Why does `/api/v1/tasks` vs. `/api/v2/tasks` help when clients cannot update immediately?
3. What should you do before removing an old API version?
