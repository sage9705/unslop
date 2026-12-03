# Input Validation and Sanitization

*`00-foundations/13-application-security/concepts/04-input-validation-and-sanitization.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

How does checking input at the boundary differ from making data safe for a specific output context?

---

## Validation vs. Output Encoding

> Validation determines whether input meets the application's requirements. Encoding ensures data is interpreted safely when placed into a particular output context.

- **Validation (allowlist first):** Reject anything that doesn't match expected type, format, length, or allowed values (e.g., `priority` must be in `{"low", "medium", "high"}`; `title` is 1–200 chars).
- **Sanitization:** Modifying input (e.g., stripping whitespace). Beware: trying to "strip bad SQL characters" or "strip `<script>` tags" with regexes is fragile and **not** a universal security fix!
- **Context-specific protection:** Use parameterized queries for SQL, and HTML escaping when rendering into HTML.

---

## Where This Shows Up

In `examples/01-unsafe-input-handling/main.py`, you will see why rejecting invalid input via strict allowlists beats ad-hoc string stripping.

---

## Try It

Why is checking `sort in {"created_at", "-created_at"}` (an allowlist) much safer than stripping `;` and `--` from `sort`?

---

## What You Need to Understand

- Prefer strict allowlists (expected types, ranges, enums) over blacklists ("strip bad characters").
- Validation is not a replacement for parameterized SQL or output encoding.

---

## Checkpoint

1. What is the difference between validation and output encoding?
2. Why are allowlists safer than trying to strip "dangerous characters"?
