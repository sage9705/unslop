# Exercise 02: Split a Large Module

*`00-foundations/10-application-architecture/exercises/02-split-a-large-module/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

You have a single module `mega_module.py` containing functions for users (`create_user`, `get_user`), projects (`create_project`, `list_projects`), tasks (`create_task`, `complete_task`), and HTTP JSON helpers (`send_json`, `send_error`).

## What You Need to Build

1. Split the functions into cohesive modules (`users.py`, `projects.py`, `tasks.py`, `http_helpers.py`).
2. Keep every function's signature and return value identical so callers still work.
3. Verify with a quick Python script or `curl` check that all operations behave identically after the split.

## Concepts You'll Need

- [`04-modules-and-packages.md`](../../concepts/04-modules-and-packages.md)
- [`10-cohesion.md`](../../concepts/10-cohesion.md)
