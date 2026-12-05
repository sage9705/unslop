# User Accounts and Identity

*`00-foundations/14-authentication-authorization/concepts/02-user-accounts-and-identity.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Fundamental**

## The Question

How should a user account be modeled in the database so its identity stays stable over time?

---

## The User Record

```
User
----
id
email
password_hash
status
created_at
updated_at
```

Key design choices:
- **Stable `id`:** Use an immutable primary key (`id`) as the user's true identifier—never identify foreign keys by `email`, because users may change their email address later.
- **Unique `email`:** Enforce `UNIQUE` (case-normalized lowercase) so two accounts cannot claim the same email.
- **`password_hash`:** Never store the plaintext password—only the salted hash.
- **`status`:** Tracks account state (`pending`, `active`, `suspended`, `disabled`).

---

## Where This Shows Up

In `design/01-designing-the-user-identity-model.md`, you will define the SQLite schema for `users` and `sessions`.

---

## Try It

Explain what breaks if `projects.owner_email` is used as a foreign key instead of `projects.owner_id` when a user updates their email.

---

## What You Need to Understand

- A user account uses an immutable `id`, a unique normalized `email`, a `password_hash`, and an account `status`.
- Never use mutable fields like `email` as foreign keys.

---

## Checkpoint

1. Why should foreign keys reference `users.id` instead of `users.email`?
2. What is the purpose of the `status` column on a user account?
