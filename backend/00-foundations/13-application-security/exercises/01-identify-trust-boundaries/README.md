# Exercise 01: Identify Trust Boundaries

*`00-foundations/13-application-security/exercises/01-identify-trust-boundaries/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice spotting where untrusted input enters a Python web application.

## What You Need to Do

Read `POST /projects/{id}/tasks` (which reads `id` from the URL path, `X-User-Id` or cookie from headers, `title` and `priority` from JSON body, and writes to SQLite):
1. List every untrusted input crossing the trust boundary.
2. State what validation or access check is required for each one before it reaches business logic or SQLite.
