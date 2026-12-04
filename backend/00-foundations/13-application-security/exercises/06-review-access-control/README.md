# Exercise 06: Review Access Control

*`00-foundations/13-application-security/exercises/06-review-access-control/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

A Task API checks that the caller is logged in (`current_user_id`), but `GET /tasks/{id}`, `PATCH /tasks/{id}`, and `DELETE /tasks/{id}` never check whether the task belongs to `current_user_id`.

## What You Need to Build

1. Add an ownership check (`project.owner_id == current_user_id`) before reading, updating, or deleting a task.
2. Return `403 Forbidden` (or `404 Not Found` if hiding existence) when another user tries to access it.
3. Write `unittest` tests proving User 2 cannot read or delete User 1's task.
