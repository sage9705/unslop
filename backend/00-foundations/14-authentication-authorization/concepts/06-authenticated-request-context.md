# Authenticated Request Context

*`00-foundations/14-authentication-authorization/concepts/06-authenticated-request-context.md`, part of [Unslop](https://github.com/sage9705/unslop)*

> **Core**

## The Question

HTTP is stateless—each request arrives independently. How does the server know *which* user sent `GET /tasks`?

---

## Attaching Identity to Each Request

1. **Unauthenticated request:** No valid session cookie or token is present. `current_user` is `None`.
2. **Authenticated request:** The request carries a valid credential (session cookie or bearer token). The server looks up the active session, resolves the user account, and attaches `current_user` to the request context.

Every downstream handler and service reads `current_user` from that verified server-side context—**never** from a `user_id` field sent in the client's JSON body.

---

## Where This Shows Up

In `examples/09-authentication-dependencies/server.py`, a shared helper resolves `current_user` once before passing it to route handlers.

---

## Try It

Explain what happens if `POST /tasks` trusts `data["user_id"]` from the JSON body instead of `current_user["id"]`.

---

## What You Need to Understand

- HTTP does not remember logins automatically; each request must carry a credential the server verifies.
- Downstream handlers rely on a server-resolved `current_user` context, never client-supplied user IDs.

---

## Checkpoint

1. What is the difference between an unauthenticated and an authenticated request context?
2. Why must `user_id` come from the verified session, not the request body?
