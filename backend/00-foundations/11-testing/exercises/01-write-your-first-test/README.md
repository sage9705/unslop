# Exercise 01: Write Your First Test

*`00-foundations/11-testing/exercises/01-write-your-first-test/`, part of [Unslop](https://github.com/sage9705/unslop)*

## The Problem

Practice writing basic `unittest` assertions using Arrange–Act–Assert.

## What You Need to Build

1. Create `strings.py` with `slugify(text)` (lowercases, trims, and replaces spaces with `-`).
2. Create `test_strings.py` using `unittest.TestCase` and test:
   - `"Hello World"` → `"hello-world"`
   - `"  Task API  "` → `"task-api"`
   - `""` → `""`
3. Run `python -m unittest -v` and confirm all tests pass.
