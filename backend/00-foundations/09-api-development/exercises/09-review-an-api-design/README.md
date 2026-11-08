# Exercise 09: Review an API Design

*`00-foundations/09-api-development/exercises/09-review-an-api-design/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A developer wrote the following API for a bug tracker. It works, but the design has serious inconsistencies and problems. Your job is to review it, identify every flaw, and redesign it.

---

## The Poorly Designed API

```
GET  /getAllBugs
POST /createBug
GET  /bug?bugId=14
POST /deleteBug?id=14
POST /bugs/14/markFixed
GET  /users/fetch/5/bugs
```

Sample responses from that API:

**`GET /getAllBugs`** (Status: `200 OK`):
```json
[
  { "bugId": 14, "bug_title": "Crash on login", "isFixed": "no", "reporterPasswordHash": "$2b$..." }
]
```

**`POST /createBug`** with `{"bug_title": ""}` (Status: `200 OK`):
```json
{
  "ok": false,
  "msg": "something went wrong"
}
```

**`GET /bug?bugId=9999`** (Status: `200 OK`):
```json
{
  "error": "null"
}
```

---

## What You Need to Do

Write a `review.md` file with three sections:

1. **Problems Identified:** List at least 8 specific design flaws (covering endpoints, HTTP methods, status codes, response shapes, casing, sensitive data, validation, and error format).
2. **Redesigned API:** Write a clean, resource-oriented endpoint table (`GET`, `POST`, `PATCH`, `DELETE`) with query parameters for filtering/pagination.
3. **Example Payloads:** Show redesigned JSON responses for:
   - `GET /bugs` (paginated)
   - `POST /bugs` (`201 Created`)
   - `POST /bugs` with empty `title` (`400 Bad Request`)
   - `GET /bugs/9999` (`404 Not Found`)

## Concepts You'll Need

All concepts from `01-what-is-an-api.md` through `15-api-contracts.md`.

## Self Check

Check your redesign against these questions:
- Are there any verbs left in URLs?
- Does every failure return a `4xx` status code instead of `200`?
- Are field names, types, and error envelopes consistent across every endpoint?
