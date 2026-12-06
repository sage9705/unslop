# Exercise 01: Model a User Account

*`00-foundations/14-authentication-authorization/exercises/01-model-a-user-account/`, part of [Unslop](https://github.com/sage9705/unslop)*

## What You Need to Build

Create a SQLite `schema.sql` for `users` (`id`, `email`, `password_hash`, `role`, `status`, `created_at`, `updated_at`) with appropriate `NOT NULL`, `UNIQUE`, and `CHECK` constraints, and write a brief note explaining why `id` (not `email`) is used for foreign keys.
