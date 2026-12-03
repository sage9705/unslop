# Design Task 01: Identifying Trust Boundaries

*`00-foundations/13-application-security/design/01-identifying-trust-boundaries.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Map the trust boundaries in the **Task Management API** (browser frontend, mobile app, Python HTTP server, SQLite database, and an external email service).

## Your Task

1. Draw the data flow from clients → API → Services → Database → External Email Service.
2. Mark every **trust boundary** where untrusted data enters a component.
3. For each boundary, write down what check must happen right there (e.g., JSON parsing, schema validation, ownership check, parameterized SQL).
4. Explain why a check performed in the browser JavaScript does **not** protect the API boundary.

## Next Step

Move to [`02-identifying-sensitive-data.md`](./02-identifying-sensitive-data.md).
