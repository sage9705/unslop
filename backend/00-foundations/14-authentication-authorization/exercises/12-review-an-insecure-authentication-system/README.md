# Exercise 12: Review an Insecure Authentication System

*`00-foundations/14-authentication-authorization/exercises/12-review-an-insecure-authentication-system/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Audit [`insecure_auth.py`](./insecure_auth.py). List every authentication and authorization flaw you find (plaintext passwords, predictable session IDs, account enumeration on login, logout not revoking server session, missing ownership check, client-supplied `user_id`), explain how each can be exploited, and rewrite `insecure_auth.py` securely.
