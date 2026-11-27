# Exercise 06: Test API Endpoints

*`00-foundations/11-testing/exercises/06-test-api-endpoints/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Test the externally observable HTTP contract of your Task API.

## What You Need to Build

Start your server on `("localhost", 0)` in `setUp()` and write tests verifying:
1. `POST /tasks` returns `201`, `Content-Type: application/json`, and the created task.
2. `GET /tasks` returns `200` and includes the created task.
3. `PATCH /tasks/<id>` updates only the provided fields and returns `200`.
4. `DELETE /tasks/<id>` returns `204` with an empty body, and a subsequent `GET /tasks/<id>` returns `404`.
