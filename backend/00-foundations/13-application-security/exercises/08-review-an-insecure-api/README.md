# Exercise 08: Review an Insecure API

*`00-foundations/13-application-security/exercises/08-review-an-insecure-api/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Inspect [`insecure_api.py`](./insecure_api.py). It runs and passes basic happy-path requests, yet it contains at least 6 independent security weaknesses.

## What You Need to Do

1. Read `insecure_api.py` carefully and list every security issue you find (secrets, SQL injection, sensitive data exposure, missing ownership check, leaked exception, missing rate limit/validation).
2. Safely reproduce each flaw against your **local** instance of `insecure_api.py`.
3. Write a short `review.md` explaining the impact of each issue and rewrite `insecure_api.py` to fix all of them.
