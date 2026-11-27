# Exercise 07: Test Error Handling

*`00-foundations/11-testing/exercises/07-test-error-handling/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Verify that every failure mode returns the expected HTTP status code and uniform JSON error envelope.

## What You Need to Build

Write negative API tests checking:
1. Malformed JSON body → `400` with `error.code == "INVALID_JSON"`.
2. Empty `title` → `400` with `error.code == "VALIDATION_ERROR"` and `"title"` in `error.details`.
3. Missing task ID (`GET /tasks/999`) → `404` with `error.code == "NOT_FOUND"`.
4. Duplicate user email → `409` with `error.code == "CONFLICT"`.
5. Unsupported HTTP method (`DELETE /tasks`) → `405` with `Allow` header.
