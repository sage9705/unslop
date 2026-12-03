# Design Task 02: Identifying Sensitive Data

*`00-foundations/13-application-security/design/02-identifying-sensitive-data.md`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Scenario

Inspect all data stored by the **Task Management API**: user accounts (`id`, `name`, `email`, `password_hash`), projects (`id`, `owner_id`, `name`), tasks (`id`, `project_id`, `title`, `completed`), server config (`DB_PASSWORD`, `SECRET_KEY`), and error tracebacks.

## Your Task

Classify every piece of data into four buckets and explain how you will protect each:

1. **Public / non-sensitive** (e.g., API version or health status).
2. **Belongs to individual users** (private projects, tasks, emails—requires ownership checks).
3. **Must never appear in API responses** (`password_hash`, `SECRET_KEY`, stack traces).
4. **Configuration secrets** (must come from environment variables, never committed to Git).

## Next Step

Move to [`03-reviewing-api-security.md`](./03-reviewing-api-security.md).
