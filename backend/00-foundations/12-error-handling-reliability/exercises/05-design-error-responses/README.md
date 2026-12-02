# Exercise 05: Design Error Responses

*`00-foundations/12-error-handling-reliability/exercises/05-design-error-responses/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Ensure every failure in an HTTP server returns a consistent, safe JSON error envelope without exposing internal details.

## What You Need to Build

Write an HTTP handler with a central `_handle_exception(exc)` method that maps:
- `ValidationError` → `400` (`VALIDATION_ERROR` with `details`)
- `NotFoundError` → `404` (`NOT_FOUND`)
- `ConflictError` → `409` (`CONFLICT`)
- Any other `Exception` → `500` (`INTERNAL_ERROR` with a generic message, logged with `logger.exception`).
